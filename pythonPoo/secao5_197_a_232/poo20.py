
from abc import ABC,abstractmethod

class Notificacao(ABC):
    def __init__(self,msg) -> None:
        self.mensagem = msg

    @abstractmethod
    def enviar(self) -> bool: ...


class NotificacaoEmail(Notificacao):
    def enviar(self):
        print('Enviando E-mail:', self.mensagem)
        return True

class NotificacaoSMS(Notificacao):
    def enviar(self):
        print('Enviando SMS:', self.mensagem)
        return True # return False 

def notificar(notificacao : Notificacao):
    notificacao_enviada = notificacao.enviar()

    if notificacao_enviada:
        print('Notificação enviada')
    else:
        print('Notificação não enviada')

notificar(NotificacaoEmail('Testeando E-mail'))

# Outra maneira
notificacao_sms = NotificacaoSMS('Testando SMS')
notificar(notificacao_sms)