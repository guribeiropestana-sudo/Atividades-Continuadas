# Avaliação Continuada 3 - 1 ponto
# PROJETO DE VENDAS - parte 1
# Exercicios de estatisticas de vendas.
# Entrega - dia 17/05/2026
from conexao import conectar, fechar_conexao
from datetime import datetime

def total_vendas_periodo():

    conexao = conectar()

    if not conexao:
        print("Erro ao conectar ao banco.")
        return

    try:

        cursor = conexao.cursor(dictionary=True)

        # VALIDACAO DATA INICIAL
        while True:

            try:

                data_inicial = input(
                    "Digite a data inicial (AAAA-MM-DD): "
                ).strip()

                datetime.strptime(data_inicial, "%Y-%m-%d")

                break

            except ValueError:
                print("Data inicial invalida!")

        # VALIDACAO DATA FINAL
        while True:

            try:

                data_final = input(
                    "Digite a data final (AAAA-MM-DD): "
                ).strip()

                datetime.strptime(data_final, "%Y-%m-%d")

                break

            except ValueError:
                print("Data final invalida!")

        sql = """
        SELECT

            SUM(valor_final) AS faturamento_total,

            COUNT(id) AS quantidade_vendas,

            AVG(valor_final) AS ticket_medio,

            SUM(desconto) AS total_descontos

        FROM vendas

        WHERE DATE(data_e_hora)
        BETWEEN %s AND %s
        """

        valores = (data_inicial, data_final)

        cursor.execute(sql, valores)

        resultado = cursor.fetchone()

        print("\n" + "=" * 70)
        print("               RELATORIO DE VENDAS POR PERIODO")
        print("=" * 70)

        if resultado:

            faturamento = resultado["faturamento_total"] or 0
            quantidade = resultado["quantidade_vendas"] or 0
            ticket = resultado["ticket_medio"] or 0
            descontos = resultado["total_descontos"] or 0

            print(f"\nPeriodo analisado....: {data_inicial} ate {data_final}")

            print("-" * 70)

            print(f"Faturamento Total....: R$ {faturamento:.2f}")
            print(f"Quantidade Vendas....: {quantidade}")
            print(f"Ticket Medio.........: R$ {ticket:.2f}")
            print(f"Total Descontos......: R$ {descontos:.2f}")

            print("\n" + "=" * 70)

        else:
            print("\nNenhuma venda encontrada nesse periodo.")

    except Exception as erro:
        print(f"\nErro ao gerar relatorio: {erro}")

    finally:
        fechar_conexao(conexao)

def qtd_vendas_por_vendedor():

    conexao = conectar()

    if not conexao:
        print("Erro ao conectar ao banco.")
        return

    try:

        cursor = conexao.cursor(dictionary=True)

        sql = """
        SELECT 
            vendedores.nome AS vendedor,

            COUNT(vendas.id) AS quantidade_vendas,

            SUM(vendas.valor_final) AS faturamento_total,

            AVG(vendas.valor_final) AS ticket_medio

        FROM vendas

        INNER JOIN vendedores
            ON vendas.id_vendedor = vendedores.id

        GROUP BY vendedores.nome

        ORDER BY quantidade_vendas DESC
        """

        cursor.execute(sql)

        resultados = cursor.fetchall()

        print("\n" + "=" * 70)
        print("            QUANTIDADE DE VENDAS POR VENDEDOR")
        print("=" * 70)

        if resultados:

            for posicao, linha in enumerate(resultados, start=1):

                print(f"\n#{posicao} VENDEDOR")

                print("-" * 70)

                print(f"Nome..................: {linha['vendedor']}")
                print(f"Quantidade de vendas..: {linha['quantidade_vendas']}")
                print(f"Faturamento total.....: R$ {linha['faturamento_total']:.2f}")
                print(f"Ticket medio..........: R$ {linha['ticket_medio']:.2f}")

            print("\n" + "=" * 70)

        else:
            print("\nNenhuma venda encontrada.")

    except Exception as erro:
        print(f"\nErro ao gerar relatório: {erro}")

    finally:
        fechar_conexao(conexao)

def ticket_medio_geral():

    conexao = conectar()

    if not conexao:
        print("Erro ao conectar ao banco.")
        return

    try:

        cursor = conexao.cursor(dictionary=True)

        sql = """
        SELECT 
            AVG(valor_final) AS ticket_medio,

            COUNT(id) AS total_vendas,

            SUM(valor_final) AS faturamento_total,

            MAX(valor_final) AS maior_venda,

            MIN(valor_final) AS menor_venda

        FROM vendas
        """

        cursor.execute(sql)

        resultado = cursor.fetchone()

        print("\n" + "=" * 70)
        print("                    TICKET MEDIO GERAL")
        print("=" * 70)

        if resultado:

            ticket_medio = resultado["ticket_medio"] or 0
            total_vendas = resultado["total_vendas"] or 0
            faturamento = resultado["faturamento_total"] or 0
            maior_venda = resultado["maior_venda"] or 0
            menor_venda = resultado["menor_venda"] or 0

            print(f"\nQuantidade de vendas..: {total_vendas}")
            print(f"Faturamento total.....: R$ {faturamento:.2f}")
            print(f"Ticket medio..........: R$ {ticket_medio:.2f}")
            print(f"Maior venda...........: R$ {maior_venda:.2f}")
            print(f"Menor venda...........: R$ {menor_venda:.2f}")

            print("\n" + "=" * 70)

        else:
            print("\nNenhuma venda encontrada.")

    except Exception as erro:
        print(f"\nErro ao gerar relatório: {erro}")

    finally:
        fechar_conexao(conexao)

def ticket_medio_por_vendedor():
    conexao = conectar()
    if not conexao:
        print('Problemas ao conectar com o banco.')
        return
    
    try:
        cursor = conexao.cursor(dictionary=True)

        sql = """
        SELECT 
            vendedores.nome AS nome,
            AVG(vendas.valor_final) AS ticket_medio,
            COUNT(vendas.id) AS quantidade_vendas,
            SUM(vendas.valor_final) AS faturamento_total

        FROM vendas

        INNER JOIN vendedores
            ON vendas.id_vendedor = vendedores.id
        GROUP BY vendedores.nome
        ORDER BY ticket_medio DESC"""
        
        cursor.execute(sql)
        
        resultado = cursor.fetchall()

        print("\n========================================")
        print("      TICKET MEDIO POR VENDEDOR")
        print("========================================\n")

        if resultado:
            for posicao, linha in enumerate(resultado, start =1):
                print(f'{posicao}° Lugar')
                print(f"Vendedor........: {linha['nome']}")
                print(f"Ticket medio....: R$ {linha['ticket_medio']:.2f}")
                print(f"Qtd vendas......: {linha['quantidade_vendas']}")
                print(f"Faturamento.....: R$ {linha['faturamento_total']:.2f}")
                
                print('-'*60)

        else:
            print('Nenhuma venda encontrada.')
    
    except Exception as erro:
        print(f'Erro: {erro}')
    
    finally:
        fechar_conexao(conexao)

def produto_mais_vendido_qtd():
    conexao = conectar()
    if not conexao:
        print('Erro ao conectar o banco.')
        return
    try:
        cursor = conexao.cursor(dictionary=True)
        
        sql = """
        SELECT 
            produtos.descricao AS produto,
            SUM(vendas_produtos.quantidade) AS total_vendido,
            SUM(vendas_produtos.valor_total) AS faturamento_total

        FROM vendas_produtos

        INNER JOIN produtos
            ON vendas_produtos.id_produto = produtos.id

        GROUP BY produtos.descricao

        ORDER BY total_vendido DESC

        LIMIT 1
        """

        cursor.execute(sql)

        resultados = cursor.fetchone()


        print("\n===================================================")
        print("          PRODUTO MAIS VENDIDO")
        print("===================================================\n")
        if resultados:
            print(f'Produtos............: {resultados['produto']}')
            print(f'Quantidade vendida..: {resultados['total_vendido']}')
            print(f'Faturamento total...: R$ {resultados['faturamento_total']:.2f}')
    
            print('-'*55)
    
    except Exception as erro: 
        print(f'Erro: {erro}')

    finally:
        fechar_conexao(conexao)

def produto_mais_rentavel_valor():
    conexao = conectar()
    if not conexao:
        print('Erro ao conecatar o banco.')
        return
    try:
        cursor = conexao.cursor(dictionary=True)
        sql =""" 
        SELECT 
            produtos.descricao AS produto,
            SUM(vendas_produtos.valor_total) AS faturamento_total,
            SUM(vendas_produtos.quantidade) AS quantidade_vendida
        FROM vendas_produtos
        INNER JOIN produtos
            ON vendas_produtos.id_produto = produtos.id
        GROUP BY produtos.descricao
        ORDER BY faturamento_total DESC
        LIMIT 1"""

        cursor.execute(sql)
        
        resultados = cursor.fetchone()

        print("\n===================================================")
        print("          PRODUTO MAIS RENTAVEL")
        print("===================================================\n")

        if resultados:
            print(f'Produto.............: {resultados['produto']}')
            print(f'Faturamento total...: R$ {resultados['faturamento_total']:.2f}')
            print(f'Quantidade vendida..:{resultados['quantidade_vendida']}')

            print('-'*55)
    except Exception as erro:
        print(f'Erro:{erro}')

    finally:
        fechar_conexao(conexao)

def total_descontos_aplicados():
    conexao = conectar()
    if not conexao:
        print('Erro ao conectar o banco.')
        return
    try:
        cursor = conexao.cursor(dictionary=True)
        sql= """
        SELECT 
            SUM(desconto) AS total_descontos,
            COUNT(id) AS total_vendas,
            AVG(desconto) AS media_desconto

        FROM vendas"""
        cursor.execute(sql)
        resultados = cursor.fetchone()

        print("\n===================================================")
        print("         TOTAL DE DESCONTOS APLICADOS")
        print("===================================================\n")

        if resultados:
            
            total_descontos = resultados['total_descontos'] or 0
            total_vendas = resultados['total_vendas'] or 0 
            media_desconto = resultados['media_desconto'] or 0

            print(f'Total de descontos...: R${total_descontos:.2f}')
            print(f'Quantidade de vendas..: {total_vendas}')
            print(f'Média descontos......: R${media_desconto:.2f}')

            print('-'*55)
        else:
            print('Nenhum dado encontrado.')
        
    except Exception as erro:
        print(f'Erro: {erro}')

    finally:
        fechar_conexao(conexao)

def percentual_desconto_medio():
    conexao = conectar()
    if not conexao:
        print('Erro ao conectar o banco.')
        return
    try:
        cursor = conexao.cursor(dictionary=True)

        sql = """
        SELECT 
            AVG(
                (desconto / (valor_final + desconto)) * 100
            ) AS percentual_medio,

            SUM(desconto) AS total_descontos,

            COUNT(id) AS total_vendas

        FROM vendas

        WHERE valor_final > 0
        """
        cursor.execute(sql)
        resultados = cursor.fetchone()

        print("\n===================================================")
        print("        PERCENTUAL MÉDIO DE DESCONTO")
        print("===================================================\n")

        if resultados:
            percentual = resultados['percentual_medio'] or 0
            total_descontos = resultados['total_descontos'] or 0 
            total_vendas = resultados['total_vendas'] or 0
            print(f'Percentual médio....: {percentual:.2f}%')
            print(f'Total descontos.....: R${total_descontos:.2f}')
            print(f'Total de vendas.....: {total_vendas}')
            
            print('-'*55)
    
    except Exception as erro:
        print(f'Erro: {erro}')

    finally:
        fechar_conexao(conexao)

def faturamento_por_dia():
    conexao = conectar()
    if not conexao:
        print('Erro ao conectar o banco.')
        return
    try:
        cursor = conexao.cursor(dictionary=True)
        sql = """
        SELECT 
            DATE(data_e_hora) AS data_venda,

            SUM(valor_final) AS faturamento_total,

            COUNT(id) AS quantidade_vendas,

            AVG(valor_final) AS ticket_medio

        FROM vendas

        GROUP BY DATE(data_e_hora)

        ORDER BY data_venda ASC
        """

        cursor.execute(sql)

        resultados = cursor.fetchall()

        print("\n===================================================")
        print("              FATURAMENTO POR DIA")
        print("===================================================\n")
        if resultados:
            for linha in resultados:
                print(f'Data.................: {linha['data_venda']}')
                print(f'Faturamento total....: R${linha['faturamento_total']:.2f}')
                print(f'Quantidade vendas....: {linha['quantidade_vendas']}')
                print(f'Ticket médio.........: {linha['ticket_medio']:.2f}')
                
                print('-'*55)
        else:
            print('Nenhuma venda encontrada.')

    except Exception as erro:
        print(f'Erro: {erro}')

    finally:
        fechar_conexao(conexao)

def top_3_vendedores_faturamento():
    conexao = conectar()
    if not conexao:
        print('Erro ao conectar o banco.')
        return
    try:
        cursor = conexao.cursor(dictionary=True)
        sql ="""
        SELECT 
            vendedores.nome AS vendedor,

            SUM(vendas.valor_final) AS faturamento_total,

            COUNT(vendas.id) AS quantidade_vendas,

            AVG(vendas.valor_final) AS ticket_medio

        FROM vendas

        INNER JOIN vendedores
            ON vendas.id_vendedor = vendedores.id

        GROUP BY vendedores.nome

        ORDER BY faturamento_total DESC

        LIMIT 3
        """
        cursor.execute(sql)
        resultados = cursor.fetchall()

        print("\n===================================================")
        print("        TOP 3 VENDEDORES - FATURAMENTO")
        print("===================================================\n")

        if resultados:
            for posicao, linha in enumerate(resultados, start=1):

                print(f'{posicao}° lugar')

                print(f'Vendedor...........: {linha['vendedor']}')
                print(f'Faturamento total..: R${linha['faturamento_total']:.2f}')
                print(f'Quantidade vendas..: {linha['quantidade_vendas']}')
                print(f'Ticket médio.......: R${linha['ticket_medio']:.2f}')

                print('-'*55)
        else:
            print('Nenhum dado encontrado.')

    except Exception as erro:
        print(F'Erro: {erro}')

    finally:
        fechar_conexao(conexao)


def menu_relatorios():
    opcoes = {
        "1": ("Total de vendas por periodo", total_vendas_periodo),
        "2": ("Quantidade de vendas por vendedor", qtd_vendas_por_vendedor),
        "3": ("Ticket medio geral", ticket_medio_geral),
        "4": ("Ticket medio por vendedor", ticket_medio_por_vendedor),
        "5": ("Produto mais vendido por quantidade", produto_mais_vendido_qtd),
        "6": ("Produto mais rentavel por faturamento", produto_mais_rentavel_valor),
        "7": ("Total de descontos aplicados", total_descontos_aplicados),
        "8": ("Percentual medio de desconto", percentual_desconto_medio),
        "9": ("Faturamento por dia", faturamento_por_dia),
        "10": ("Top 3 vendedores por faturamento", top_3_vendedores_faturamento),
    }

    while True:
        print("\n=== MENU AC3 - RELATORIOS ===")
        for codigo, (descricao, _) in opcoes.items():
            print(f"{codigo} - {descricao}")
        print("0 - Voltar")

        escolha = input("Escolha uma opcao: ").strip()

        if escolha == "0":
            print("Voltando ao menu principal.")
            break

        if escolha in opcoes:
            descricao, funcao = opcoes[escolha]
            print(f"\nGerando relatorio: {descricao}")
            funcao()

        else:
            print("Opcao invalida. Tente novamente.")
