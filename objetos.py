from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Dict

class Pessoa(ABC):
    """Classe abstrata base que representa uma pessoa em diferentes fases da vida"""
    
    def __init__(self, nome: str, idade: int, localizacao: str):
        self._nome = nome  # Encapsulamento - atributo protegido
        self._idade = idade
        self._localizacao = localizacao
        self._interesses = []
        self._habilidades = []
        self._personalidade = []
        self._experiencias = []
    
    # Métodos de acesso (Encapsulamento)
    @property
    def nome(self):
        return self._nome
    
    @property
    def idade(self):
        return self._idade
    
    @property
    def localizacao(self):
        return self._localizacao
    
    def adicionar_interesse(self, interesse: str):
        self._interesses.append(interesse)
    
    def adicionar_habilidade(self, habilidade: str):
        self._habilidades.append(habilidade)
    
    def adicionar_experiencia(self, experiencia: str):
        self._experiencias.append(experiencia)
    
    def mudar_localizacao(self, nova_localizacao: str):
        print(f"📍 Mudando de {self._localizacao} para {nova_localizacao}")
        self._localizacao = nova_localizacao
    
    def crescer(self, nova_idade: int):
        self._idade = nova_idade
        print(f"🎂 Agora tenho {self._idade} anos!")
    
    @abstractmethod
    def apresentar_fase(self):
        """Método abstrato para apresentar cada fase da vida"""
        pass
    
    def mostrar_status(self):
        print(f"\n--- STATUS ATUAL ---")
        print(f"Nome: {self._nome}")
        print(f"Idade: {self._idade} anos")
        print(f"Localização: {self._localizacao}")
        print(f"Interesses: {', '.join(self._interesses)}")
        print(f"Habilidades: {', '.join(self._habilidades)}")
        print(f"Personalidade: {', '.join(self._personalidade)}")

class PrimeirasMemoria(Pessoa):
    """Herança - Classe filha representando dos 0 aos 5 anos"""
    
    def __init__(self, nome: str, idade: int, localizacao: str):
        super().__init__(nome, idade, localizacao)
        self._personalidade = ["energético", "brincalhão"]
        self._primeira_palavra = "Papa"
    
    def apresentar_fase(self):
        print(f"\n🍼 === PRIMEIRAS MEMÓRIAS (0-5 anos) ===")
        print(f"Primeira palavra: {self._primeira_palavra}")
        print("Adorava brincar com as roupas do papai no chão")
        print("Mudança de Porto Alegre para Cachoeira do Sul aos 3 anos")
        print("Começei a pré-escola com 4 anos")
        print("Aos 5 anos descobri que seria irmão de uma garotinha!")
    
    def descobrir_irmao(self):
        print("👶 Vou ser irmão mais velho!")
        self.adicionar_experiencia("Vai ser irmão mais velho")

class CriancaEscolar(Pessoa):
    """Herança - Classe filha representando dos 6 aos 10 anos"""
    
    def __init__(self, nome: str, idade: int, localizacao: str):
        super().__init__(nome, idade, localizacao)
        self._personalidade = ["respondão", "brigão", "observador"]
        self._tem_irma = True
        self._caligrafia_ruim = True
    
    def apresentar_fase(self):
        print(f"\n🎒 === CRIANÇA ESCOLAR (6-10 anos) ===")
        print("Minha irmã nasceu e eu adorava observá-la")
        print("Caligrafia horrível (e continua até hoje! 😅)")
        print("Não gostava da escola - acordar às 6h era terrível")
        print("Era mais respondão e brigão nesta época")
        print("Pais se separaram temporariamente")
        print("Ganhei um PlayStation 2 aos 8-9 anos")
        print("Ganhei meu primeiro computador perto dos 10 anos")
    
    def ganhar_console(self, console: str):
        print(f"🎮 Ganhei um {console}!")
        self.adicionar_interesse("jogos eletrônicos")
        self.adicionar_experiencia(f"Primeiro contato com {console}")
    
    def visitar_pai_porto_alegre(self):
        print("🚌 Visitando papai em Porto Alegre nos fins de semana")

class PreAdolescente(Pessoa):
    """Herança - Classe filha representando dos 11 aos 15 anos"""
    
    def __init__(self, nome: str, idade: int, localizacao: str):
        super().__init__(nome, idade, localizacao)
        self._personalidade = ["calmo", "recluso", "leitor"]
        self.adicionar_interesse("tecnologia")
        self.adicionar_interesse("jogos")
        self.adicionar_interesse("leitura")
        self.adicionar_habilidade("facilidade com tecnologia")
    
    def apresentar_fase(self):
        print(f"\n📚 === PRÉ-ADOLESCENTE (11-15 anos) ===")
        print("Parei com comportamento agressivo, fiquei mais calmo e recluso")
        print("Adorava jogar no computador e vídeo game")
        print("Sempre tive facilidade com tecnologia")
        print("Gostava de ir na biblioteca ler no intervalo")
        print("Fase das 'namoradinhas' - que vergonha! 😳")
        print("Fui selecionado para olimpíadas de matemática mas fiz birra e não fui")
    
    def transformacao_personalidade(self):
        """Polimorfismo - método específico desta fase"""
        print("🔄 TRANSFORMAÇÃO: De brigão para calmo e recluso")
        self._personalidade.remove("brigão") if "brigão" in self._personalidade else None
        self._personalidade.extend(["calmo", "recluso", "introvertido"])
    
    def recusar_olimpiada_matematica(self):
        print("🏆 Fui selecionado para olimpíadas de matemática, mas não quis ir (que bobagem!)")
        self.adicionar_habilidade("aptidão matemática")

class AdolescenteTecnico(Pessoa):
    """Herança - Classe filha representando dos 16 aos 18 anos"""
    
    def __init__(self, nome: str, idade: int, localizacao: str):
        super().__init__(nome, idade, localizacao)
        self._personalidade = ["preguiçoso", "inteligente", "esforço mínimo"]
        self._curso_tecnico = "Técnico em Agropecuária"
        self.adicionar_habilidade("inteligência natural")
        self.adicionar_habilidade("boas notas com pouco esforço")
    
    def apresentar_fase(self):
        print(f"\n🌱 === ADOLESCENTE TÉCNICO (16-18 anos) ===")
        print(f"Cursando {self._curso_tecnico} (ideia do pai)")
        print("Não estava muito afim no início, mas me formei")
        print("Matérias favoritas: trabalho no campo, horta e cálculos de produtividade")
        print("Odiava Desenho Técnico (não sei desenhar bem)")
        print("Não peguei quartel - iria estagiar")
        print("Conheci a AMF no Student Week")
        print("Fiz ENEM - bem em exatas e natureza, fraco em redação")
    
    def descobrir_vocacao(self):
        """Polimorfismo - método de transformação específico"""
        print("💡 MOMENTO DECISIVO: Algo despertou em mim para Sistemas de Informação!")
        self.adicionar_interesse("sistemas de informação")
        self.adicionar_experiencia("Mudança de rumo: de Agronomia para TI")
    
    def primeira_viagem_internacional(self):
        print("✈️ Primeira viagem internacional - Grécia com a faculdade!")
        print("Primeira vez saindo do RS e do Brasil")
        self.adicionar_experiencia("Viagem internacional para Grécia")

class JovemAdultoUniversitario(Pessoa):
    """Herança - Classe filha representando dos 19 anos até atualmente"""
    
    def __init__(self, nome: str, idade: int, localizacao: str):
        super().__init__(nome, idade, localizacao)
        self._personalidade = ["dedicado", "reconhecido", "em crescimento"]
        self._curso_superior = "Sistemas de Informação"
        self._experiencias_profissionais = []
        self.adicionar_interesse("ciência de dados")
        self.adicionar_habilidade("suporte técnico")
        self.adicionar_habilidade("relacionamento com pessoas")
    
    def apresentar_fase(self):
        print(f"\n💻 === JOVEM ADULTO UNIVERSITÁRIO (19-atual) ===")
        print("Mudei para o Recanto em 2024 - morando na casa do estudante")
        print("Experiências profissionais:")
        print("- Freelancer de suporte TI para palestras da faculdade")
        print("- Experiência na BaitaTech")
        print("- Projeto JET")
        print("- Evolution (escolha atual)")
        print("Viagem para Belo Horizonte em 2024")
        print("Atualmente com 20 anos, farei 21 em 20 de outubro")
        print("Primeira experiência em ciência de dados")
    
    def iniciar_carreira_ti(self):
        """Polimorfismo - método de crescimento profissional"""
        print("🚀 EVOLUÇÃO PROFISSIONAL: Iniciando carreira em TI")
        experiencias = [
            "Freelancer suporte TI",
            "BaitaTech",
            "Projeto JET",
            "Evolution - Suporte"
        ]
        for exp in experiencias:
            self._experiencias_profissionais.append(exp)
            print(f"  ✅ {exp}")
    
    def transicao_ciencia_dados(self):
        print("📊 NOVA FASE: Transição para Ciência de Dados")
        self.adicionar_interesse("análise de dados")
        self.adicionar_interesse("machine learning")
        self.adicionar_habilidade("análise de dados")

# Classe para gerenciar o ciclo de vida
class CicloVida:
    """Classe para gerenciar as transformações e o ciclo de vida"""
    
    def __init__(self, nome_pessoa: str):
        self.nome = nome_pessoa
        self.fases = []
        self.fase_atual = None
    
    def criar_ciclo_completo(self):
        """Cria e executa todo o ciclo de vida"""
        print(f"🌟 === INICIANDO CICLO DE VIDA DE {self.nome.upper()} ===")
        
        # Fase 1: Primeiras Memórias (0-5 anos)
        fase1 = PrimeirasMemoria(self.nome, 5, "Cachoeira do Sul")
        fase1.apresentar_fase()
        fase1.descobrir_irmao()
        fase1.mostrar_status()
        self.fases.append(fase1)
        
        print("\n" + "="*50)
        
        # Fase 2: Criança Escolar (6-10 anos)
        fase2 = CriancaEscolar(self.nome, 10, "Cachoeira do Sul")
        fase2.apresentar_fase()
        fase2.ganhar_console("PlayStation 2")
        fase2.visitar_pai_porto_alegre()
        fase2.mostrar_status()
        self.fases.append(fase2)
        
        print("\n" + "="*50)
        
        # Fase 3: Pré-Adolescente (11-15 anos)
        fase3 = PreAdolescente(self.nome, 15, "Cachoeira do Sul")
        fase3.apresentar_fase()
        fase3.transformacao_personalidade()
        fase3.recusar_olimpiada_matematica()
        fase3.mostrar_status()
        self.fases.append(fase3)
        
        print("\n" + "="*50)
        
        # Fase 4: Adolescente Técnico (16-18 anos)
        fase4 = AdolescenteTecnico(self.nome, 18, "Cachoeira do Sul")
        fase4.apresentar_fase()
        fase4.descobrir_vocacao()
        fase4.primeira_viagem_internacional()
        fase4.mostrar_status()
        self.fases.append(fase4)
        
        print("\n" + "="*50)
        
        # Fase 5: Jovem Adulto Universitário (19-atual)
        fase5 = JovemAdultoUniversitario(self.nome, 20, "Recanto")
        fase5.apresentar_fase()
        fase5.iniciar_carreira_ti()
        fase5.transicao_ciencia_dados()
        fase5.mostrar_status()
        self.fases.append(fase5)
        
        self.fase_atual = fase5
        
        print(f"\n🎯 === CICLO DE VIDA ATUAL DE {self.nome.upper()} ===")
        print("✅ Todas as transformações foram aplicadas com sucesso!")
        print("📈 Próximo objetivo: Consolidar carreira em Ciência de Dados")

def main():
    """Função principal para executar o sistema"""
    print("🎭 SISTEMA DE ORIENTAÇÃO A OBJETOS - TRAJETÓRIA DE VIDA")
    print("=" * 60)
    
    # Criar e executar o ciclo de vida
    meu_ciclo = CicloVida("Nicolas França")  
    meu_ciclo.criar_ciclo_completo()
    
    print(f"\n🏆 CONCEITOS DE POO DEMONSTRADOS:")
    print("✅ HERANÇA: Todas as fases herdam de 'Pessoa'")
    print("✅ ENCAPSULAMENTO: Atributos privados/protegidos com métodos de acesso")
    print("✅ POLIMORFISMO: Método 'apresentar_fase()' implementado diferentemente em cada classe")
    print("✅ ABSTRAÇÃO: Classe abstrata 'Pessoa' define interface comum")
    print("✅ CICLO DE VIDA: Objeto nasce, se transforma e evolui")

if __name__ == "__main__":
    main()