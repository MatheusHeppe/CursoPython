# Modularização - Entendendo os seus próprios módulos Python
# O primeiro módulo executado chama-se __main__
# Você pode importar outro módulo inteiro ou parte do módulo
# O python conhece a pasta onde o __main__ está e as pastas
# abaixo dele.
# Ele não reconhece pastas e módulos acima do __main__ por
# padrão
# O python conhece todos os módulos e pacotes presentes
# nos caminhos de sys.path
try:
    import sys
    sys.path.append('/Users/mathe/OneDrive/Documentos/CursoPython/pyIntermediario/secao4_143_a/')
except ModuleNotFoundError:
    print('Módulo não existe')
import inter31
import inter32_m 

print('Esse módulo se chama', __name__)

print(*sys.path, sep= '\n')