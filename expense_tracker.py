import argparse
from operacoes import adicionar, remover, atualizar
from armazenamento import carregar_despesas
from operacoes import montar_tabela, calcular_total, centavos_para_reais, filtrar_por_mes
import sys
from datetime import date

MESES = {1: "janeiro", 2: "fevereiro", 3: "março", 4: "abril", 5: "maio", 6: "junho",
         7: "julho", 8: "agosto", 9: "setembro", 10: "outubro", 11: "novembro", 12: "dezembro"}

def main():
    parser = argparse.ArgumentParser()
    subcomandos = parser.add_subparsers(dest='comando', required=True)
    
    add = subcomandos.add_parser('add')
    show_list = subcomandos.add_parser('list')
    delete = subcomandos.add_parser('delete')
    update = subcomandos.add_parser('update')
    summary = subcomandos.add_parser('summary')
    
    add.add_argument('--description', required=True)
    add.add_argument('--amount', required=True, type=float)
    
    delete.add_argument('--id', required=True, type=int)
    
    update.add_argument('--id', required=True, type=int)
    update.add_argument('--description', required=False, type=str)
    update.add_argument('--amount', required=False, type=float)
    
    summary.add_argument('--month', required=False, type=int)
    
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
        
    
    if args.comando == 'update':
        if args.description is None and args.amount is None:
            print("Erro: informe --description ou --amount.")
            sys.exit(1)
            
        atualizar(args.id, descricao=args.description, valor=args.amount)
        print(f"Despesa atualizada com sucesso (ID: {args.id})")
        
        
    if args.comando == 'summary':
        despesas = carregar_despesas()
        
        if args.month is None:
            total = centavos_para_reais(calcular_total(despesas))
            print(f"Total de despesas: {total}")
            return
        
        if args.month not in MESES:
            print("Erro: o mês precisa estar entre 1 e 12.")
            sys.exit(1)
        
        despesas_filtradas = filtrar_por_mes(despesas, args.month, date.today().year)
        total = centavos_para_reais(calcular_total(despesas_filtradas))
        print(f"Total de despesas de {MESES[args.month]}: {total}")
        
    
if __name__ == "__main__":
    main()