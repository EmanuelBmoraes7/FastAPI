class ContextoSimples:

    def __enter__(self):
        print("iniciar conexao")
        return self

    def __exit__(self, exc_type, exc_value, exc_tb):
        print("Fechando conexao")  

with ContextoSimples() as cs:
    print("execuçao do banco de dados")