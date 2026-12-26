import argparse
from operacoes import adicionar, remover
from armazenamento import carregar_despesas
from operacoes import montar_tabela

def main():
    parser = argparse.ArgumentParser()
    subcomandos = parser.add_subparsers(dest='comando', required=True)
    
    add = subcomandos.add_parser('add')
    show_list = subcomandos.add_parser('list')
    delete = subcomandos.add_parser('delete')
    
    add.add_argument('--description', required=True)
    add.add_argument('--amount', required=True, type=float)
    delete.add_argument('--id', required=True, type=int)
    
    args = parser.parse_args()
    
    if args.comando == 'add':
        id_despesa = adicionar(args.description, args.amount)
        print(f"Despesa adicionada com sucesso (ID: {id_despesa})")
        
    if args.comando == 'list':
        despesas = carregar_despesas()
        if not despesas:
            print("Nenhuma despesa cadastrada.")
            return 
        
        tabela = montar_tabela(despesas)
        for linha in tabela:
            print(linha)
        
    if args.comando == 'delete':
        remover(args.id)
        print(f"Despesa removida com sucesso (ID: {args.id})")
    
    
if __name__ == "__main__":
    main()