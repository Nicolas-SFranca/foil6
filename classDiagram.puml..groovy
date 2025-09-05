@startuml
class Pessoa <<abstract>> {
    #String nome
    #int idade
    #String localizacao
    #String interesses
    #String habilidades
    #String personalidade
    #String experiencias
    +getNome() : String
    +getIdade() : int
    +getLocalizacao() : String
    +adicionarInteresse(interesse)
    +adicionarHabilidade(habilidade)
    +adicionarExperiencia(experiencia)
    +mudarLocalizacao(nova_localizacao)
    +crescer(nova_idade)
    +mostrarStatus()
    +apresentarFase() *
}
class PrimeirasMemoria {
    -String primeira_palavra
    +apresentarFase()
    +descobrirIrmao()
}
class CriancaEscolar {
    -int tem_irma
    -int caligrafia_ruim
    +apresentarFase()
    +ganharConsole(console)
    +visitarPaiPortoAlegre()
}
class PreAdolescente {
    +apresentarFase()
    +transformacaoPersonalidade()
    +recusarOlimpiadaMatematica()
}
class AdolescenteTecnico {
    -String curso_tecnico
    +apresentarFase()
    +descobrirVocacao()
    +primeiraViagemInternacional()
}
class JovemAdultoUniversitario {
    -String curso_superior
    -String experiencias_profissionais
    +apresentarFase()
    +iniciarCarreiraTI()
    +transicaoCienciaDados()
}
class CicloVida {
    -String nome
    -String fases
    -Pessoa fase_atual
    +criarCicloCompleto()
}
Pessoa <|-- PrimeirasMemoria : herda
Pessoa <|-- CriancaEscolar : herda
Pessoa <|-- PreAdolescente : herda
Pessoa <|-- AdolescenteTecnico : herda
Pessoa <|-- JovemAdultoUniversitario : herda
CicloVida --> Pessoa : gerencia
note right of Pessoa
Classe abstrata base
Implementa Encapsulamento
com atributos protegidos
end note
note right of PrimeirasMemoria
0-5 anos
Primeiras memórias
e descobertas
end note
note right of CriancaEscolar
6-10 anos
Escola, PlayStation,
separação dos pais
end note
note right of PreAdolescente
11-15 anos
Transformação de
personalidade,
tecnologia
end note
note right of AdolescenteTecnico
16-18 anos
Técnico em
Agropecuária,
descoberta da TI
end note
note right of JovemAdultoUniversitario
19-atual
Faculdade, carreira
em TI, Ciência
de Dados
end note
@enduml