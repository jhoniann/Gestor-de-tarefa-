import sqlite3

banco = sqlite3.connect('tarefas.db')
cursor = banco.cursor()
cursor.execute('CREATE TABLE tarefas (tarefa TEXT)')


print('Gestor de tarefas')

while True:
    print("\n=== MENU ===")
    print('1 = Visualizar tarefas')
    print('2 = Adicionar tarefa: ')
    print('3 = Editar tarefa: ')
    print('4 = Excluir tarefa: ')
    print('5 = Sair do sistema: ')

    escolha = (input('Qual função deseja: '))

    if escolha == '1':
        print('checando dados')
        cursor.execute('SELECT * FROM tarefas')
        print(cursor.fetchall())
    
    elif escolha == '2':
        
        adicionar = input('Qual tarefa deseja adicionar: ')
        
        cursor.execute('INSERT INTO tarefas (tarefa) VALUES (?)', (adicionar,))
        banco.commit()

        print('Tarefa adicionada com sucesso') 

    elif escolha == '3':
        editar = input('Qual tarefa deseja atualizar: ')
        nova_tarefa = input('Para qual tarefa deseja atualizar: ')

        cursor.execute('UPDATE tarefas SET tarefa = ? WHERE tarefa = ?',(nova_tarefa, editar))
        banco.commit()
        print('atualizado com sucesso')

    elif escolha =='4':
        excluir = input('qual tarefa que deseja excluir: ')

        cursor.execute('DELETE from tarefas WHERE tarefa = ?',(excluir,))
        banco.commit()

        print('excluido com sucesso')
    
    elif escolha == '5':
        print('Desligando sistema...')
        break

    else:
        print('Essa opção não existe!')
        print('Opções são de 1 a 5! ')
        

    

    