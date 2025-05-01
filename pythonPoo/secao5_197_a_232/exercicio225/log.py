# Abstração
from pathlib import Path

LOG_FILE = Path(__file__).parent / 'log.txt'

class Log:
    def _log(self, msg): 
        raise NotImplementedError(
            'Implemente o método log'
        )

    def log_error(self, msg):
        return self._log(f'Erro:  {msg}')

    def log_seccess(self, msg):
        return self._log(f'Seccess:  {msg}')
                         
class LogFileMixin(Log):
    def _log(self, msg):
        msf_formatada = f'{msg} ({self.__class__.__name__})'
        with open(LOG_FILE, 'a' ,encoding='utf-8') as arquivo:
            arquivo.write(msf_formatada, )
            arquivo.write('\n')

class LogPrintMixin(Log):
    def _log(self, msg):
        print(f'{msg} ({self.__class__.__name__})')
    
if __name__ == '__main__':
    lp = LogPrintMixin()
    lp.log_error('Error')
    lp.log_seccess('Seccess')
    lf = LogFileMixin()
    lf.log_error('Error')
    lf.log_seccess('Seccess')
    print(LOG_FILE)