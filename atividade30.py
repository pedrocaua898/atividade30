# Peça ao usuário que digite uma linguagem de programação (Python, Java ou C#).
# Exiba uma breve descrição sobre o uso dessa linguagem, como “Python é muito usado em IA e análise de dados.”

linguagem = ['Python', 'Java', 'C#']

perguntalingua = input("Escolha uma linguagem que você gostaria de ver sobre (Python, Java ou C#): ")

if perguntalingua not in linguagem:
    print("Linguagem inválida. Tente novamente")

if perguntalingua == 'Python':
    print("Linguagem de programação interpretada, de alto nível, com sintaxe simples e fácil de ler, amplamente utilizada em ciência de dados, aprendizado de máquina e desenvolvimento web. ")
    
if perguntalingua == 'Java':
    print("Linguagem compilada e orientada a objetos, conhecida por sua portabilidade e uso em grandes sistemas corporativos e aplicações empresariais. ")

if perguntalingua == 'C#':
    print("Linguagem compilada desenvolvida pela Microsoft, moderna, de tipagem orientada a objetos, usada principalmente no ecossistema .NET, desenvolvimento de jogos (com a engine Unity) e aplicações de desktop. ")
