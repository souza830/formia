"""Testes do validador de cena. Rodar: python3 -m unittest discover tests"""
import copy
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / "skills/formia"
SCRIPT = SKILL / "scripts/validar_especificacao.py"
MODELO = SKILL / "templates/especificacao-cena.json"
EXEMPLO = RAIZ / "examples/especificacao-por-do-sol.json"


def rodar(caminho):
    return subprocess.run([sys.executable, str(SCRIPT), str(caminho)],
                          capture_output=True, text=True, encoding="utf-8")


class Base(unittest.TestCase):
    def setUp(self):
        self.spec = json.loads(MODELO.read_text(encoding="utf-8"))
        self.spec["intencao"] = "Personagem aponta para o sol; foco 1 e o sol."
        self.el = self.spec["elementos"][0]

    def validar(self, spec=None):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "cena.json"
            arquivo.write_text(json.dumps(self.spec if spec is None else spec),
                               encoding="utf-8")
            return rodar(arquivo)

    def assertErro(self, trecho, spec=None):
        r = self.validar(spec)
        self.assertNotIn("Traceback", r.stderr)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertRegex(r.stdout, rf"ERRO: .*{trecho}")

    def assertAviso(self, trecho):
        r = self.validar()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertRegex(r.stdout, rf"AVISO: .*{trecho}")

    def assertLimpo(self):
        r = self.validar()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("AVISO", r.stdout)

    def vizinho(self, dx=0, dy=0, camada="frente"):
        """Copia o personagem, deslocada a partir da borda direita dele."""
        b = copy.deepcopy(self.el)
        b["nome"] = "vizinho"
        b["camada"] = camada
        for campo in ("caixa", "ancora_chao"):
            b[campo][0] += self.el["caixa"][2] + dx
            b[campo][1] += dy
        self.spec["elementos"].append(b)


class Preenchimento(Base):
    def test_especificacao_preenchida_passa_sem_aviso(self):
        self.assertLimpo()

    def test_exemplo_publicado_passa_sem_aviso(self):
        r = rodar(EXEMPLO)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("AVISO", r.stdout)

    def test_modelo_sem_preencher_e_recusado(self):
        r = rodar(MODELO)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertRegex(r.stdout, "ERRO: .*intencao")

    def test_campos_vazios_sao_recusados(self):
        for campo, vazio in (("intencao", " "), ("canvas", {}), ("camera", {}),
                             ("luz", {}), ("vento", {}), ("paleta", {}),
                             ("camadas", []), ("elementos", [])):
            with self.subTest(campo=campo):
                self.assertErro(campo.rstrip("s"), {**self.spec, campo: vazio})

    def test_campos_vazios_do_elemento_sao_recusados(self):
        for campo, vazio in (("nome", ""), ("caixa", None), ("ancora_chao", None),
                             ("camada", ""), ("primitivas", []), ("materiais", [])):
            with self.subTest(campo=campo):
                spec = copy.deepcopy(self.spec)
                spec["elementos"][0][campo] = vazio
                self.assertErro(campo, spec)

    def test_camera_so_com_horizonte_e_recusada(self):
        self.spec["camera"] = {"horizonte_y": 668}
        self.assertErro("lente_mm")


class TiposEFaixas(Base):
    def test_raiz_que_nao_e_objeto(self):
        self.assertErro("objeto JSON", [])

    def test_tipos_errados_viram_mensagem(self):
        for campo in ("canvas", "camera", "luz", "vento", "paleta",
                      "camadas", "elementos"):
            for errado in (None, "texto", 5):
                with self.subTest(campo=campo, errado=errado):
                    self.assertErro(campo.rstrip("s"), {**self.spec, campo: errado})

    def test_elemento_e_camada_que_nao_sao_objetos(self):
        for campo in ("elementos", "camadas"):
            with self.subTest(campo=campo):
                self.assertErro(campo.rstrip("s"), {**self.spec, campo: ["x"]})

    def test_caixa_invalida(self):
        for caixa in ([1, 2, 3], ["a", "b", "c", "d"], [0, 0, True, 5],
                      [100, 100, 0, 50], [100, 100, 50, float("nan")]):
            with self.subTest(caixa=caixa):
                self.el["caixa"] = caixa
                self.assertErro("caixa")

    def test_nome_de_camada_que_nao_e_texto(self):
        self.el["camada"] = ["frente"]
        self.assertErro("camada")

    def test_horizonte_em_texto(self):
        self.spec["camera"]["horizonte_y"] = "meio"
        self.assertErro("horizonte_y")

    def test_elevacao_fora_da_faixa(self):
        self.spec["luz"]["principal"]["elevacao_graus"] = -500
        self.assertErro("elevacao_graus")

    def test_cor_que_nao_e_hexadecimal(self):
        self.spec["paleta"]["acento"] = "roxo"
        self.assertErro("acento")

    def test_veu_fora_da_faixa(self):
        self.spec["camadas"][0]["veu_atmosferico"] = 35
        self.assertErro("veu_atmosferico")

    def test_caixa_de_texto_malformada(self):
        self.spec["texto"]["caixa_reservada"] = [1, 2]
        self.assertErro("caixa_reservada")

    def test_primitiva_desconhecida_gera_aviso(self):
        self.el["primitivas"] = ["blob"]
        self.assertAviso("blob")

    def test_primitivas_com_acento_e_plural_sao_aceitas(self):
        self.el["primitivas"] = ["cápsulas dos membros", "Esfera do crânio"]
        self.assertLimpo()


class Geometria(Base):
    def test_elemento_na_caixa_de_texto(self):
        self.el.update(caixa=[200, 100, 300, 300], ancora_chao=[350, 400])
        self.assertAviso("caixa de texto")

    def test_margem_inferior(self):
        self.el.update(caixa=[640, 570, 220, 493], ancora_chao=[748, 1063])
        self.assertAviso("margem segura")

    def test_margem_vertical_e_proporcional_a_altura(self):
        # 96 px em 1920 = 5%; na altura de 1080, 5% = 54 px (limite y = 1026)
        self.el.update(caixa=[640, 530, 220, 493], ancora_chao=[748, 1023])
        self.assertLimpo()

    def test_ancora_fora_da_caixa_na_horizontal(self):
        self.el["ancora_chao"] = [5, 955]
        self.assertAviso("ancora_chao")

    def test_elemento_suspenso_dispensa_ancora(self):
        self.el.update(suspenso=True, ancora_chao=None)
        self.assertLimpo()

    def test_tangencia_na_mesma_camada(self):
        self.vizinho(dx=0)
        self.assertAviso("tangencia")

    def test_tangencia_entre_camadas(self):
        self.vizinho(dx=0, camada="medio")
        self.assertAviso("tangencia")

    def test_tangencia_pelo_canto(self):
        self.el.update(caixa=[600, 480, 200, 200], ancora_chao=[700, 680])
        self.vizinho(dx=0, dy=200)
        self.assertAviso("tangencia")

    def test_afastamento_e_sobreposicao_claros_passam(self):
        for dx in (24, -12):
            with self.subTest(dx=dx):
                self.spec["elementos"] = [self.el]
                self.vizinho(dx=dx)
                self.assertLimpo()


class ExcecoesDeclaradas(Base):
    def test_pecas_do_mesmo_grupo_podem_se_tocar(self):
        self.vizinho(dx=0)
        for el in self.spec["elementos"]:
            el["grupo"] = "parede de tijolos"
        self.assertLimpo()

    def test_grupos_diferentes_ainda_sao_comparados(self):
        self.vizinho(dx=0)
        for i, el in enumerate(self.spec["elementos"]):
            el["grupo"] = f"grupo {i}"
        self.assertAviso("tangencia")

    def test_peca_de_grupo_contra_elemento_solto_ainda_e_comparada(self):
        self.vizinho(dx=0)
        self.el["grupo"] = "parede"
        self.assertAviso("tangencia")

    def test_sangria_declarada_nao_gera_aviso(self):
        for caixa in ([-50, 462, 300, 493], [10, 462, 300, 493]):
            with self.subTest(caixa=caixa):
                self.el.update(caixa=caixa, ancora_chao=[100, 955], sangra=True)
                self.assertLimpo()

    def test_texto_sobreposto_declarado_nao_gera_aviso(self):
        self.el.update(caixa=[200, 100, 300, 300], ancora_chao=[350, 400],
                       sob_texto=True)
        self.assertLimpo()

    def test_uma_excecao_nao_libera_a_outra(self):
        self.el.update(caixa=[200, 100, 300, 300], ancora_chao=[350, 400],
                       sangra=True)
        self.assertAviso("caixa de texto")

    def test_excecao_mal_preenchida_e_recusada(self):
        for campo, errado in (("sangra", "sim"), ("sob_texto", 1),
                              ("suspenso", "true"), ("grupo", ""), ("grupo", 3)):
            with self.subTest(campo=campo, errado=errado):
                spec = copy.deepcopy(self.spec)
                spec["elementos"][0][campo] = errado
                self.assertErro(campo, spec)


class ArquivosEReferencias(unittest.TestCase):
    def test_arquivo_inexistente_ou_json_invalido(self):
        with tempfile.TemporaryDirectory() as pasta:
            ruim = Path(pasta) / "ruim.json"
            ruim.write_text("{", encoding="utf-8")
            for caminho in (ruim, Path(pasta) / "nao-existe.json"):
                with self.subTest(caminho=caminho.name):
                    r = rodar(caminho)
                    self.assertEqual(r.returncode, 2)
                    self.assertNotIn("Traceback", r.stderr)

    def test_prompt_mestre_cita_so_arquivos_que_existem(self):
        texto = (RAIZ / "templates/prompt-mestre.md").read_text(encoding="utf-8")
        citados = re.findall(r"`([\w./-]+\.(?:md|json|py))`", texto)
        self.assertTrue(citados)
        for caminho in citados:
            with self.subTest(caminho=caminho):
                self.assertTrue((RAIZ / caminho).is_file())


if __name__ == "__main__":
    unittest.main()
