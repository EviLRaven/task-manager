import logging
from env import env
from engine.task import TaskWork

def init_task(path: str) -> TaskWork:
    try:
        return TaskWork(path)
    except Exception as e:
        logging.error(f'Ошибка инициализации TaskWork: {e}')
        print('Ошибка при загрузке данных. Создается новый файл задач.')
        return TaskWork(path)

def view_tasks(tw: TaskWork):
    try:
        td = tw.get_task()
        if td:
            print('Список задач:')
            for key, val in td:
                d, s = val.discr, val.status
                status_text = "Выполнена" if s else "Не выполнена"
                print(f'\n[ID] - {key}:')
                print(f'| описание - {d}')
                print(f'| статус - {status_text}\n')
        else:
            print('Список задач пуст.')
    except Exception as e:
        logging.error(f'Ошибка при отображении задач: {e}')
        print('Произошла ошибка при загрузке задач.')

def menu():
    print("|=========МЕНЮ ЗАДАЧ=============|")
    print("|1 - Добавить задачу             |")
    print("|2 - Удалить задачу              |")
    print("|3 - Отметить задачу выполненной |")
    print("|4 - Получить список задач       |")
    print("|5 - Выход                       |")
    print("|================================|")


def main():
    task_works: TaskWork = init_task(env.PATH_JSON)
    if task_works is None:
        print('Критическая ошибка: не удалось инициализировать систему задач.')
        return
    
    key: int
    flag: bool = False
    while not flag:
        menu()
        try:
            key = int(input('Ваш выбор: '))
            if key == 1:
                try:
                    d: str = input('\nВведите описание задачи: ')
                    if not d.strip():
                        print('Описание задачи не может быть пустым!')
                        continue
                    task_works.add_task(d)
                    print('Задача успешно добавилась!\n')
                except Exception as e:
                    logging.error(f'Ошибка при добавлении задачи: {e}')
                    print('Ошибка при добавлении задачи.')
            elif key == 2:
                try:
                    id: str = input("Введите ID задачи: ")
                    task_works.delete_task(id)
                    print('Задача успешно удалена!\n')
                except KeyError:
                    print("Проверьте ID задачи...")
            elif key == 3:
                try:
                    id: str = input("Введите ID задачи: ")
                    task_works.change_task(id)
                    print('Статус задачи изменился!\n')
                except KeyError:
                    print("Проверьте ID задачи...")
                except Exception as e:
                    logging.error(f'Ошибка при изменении статуса задачи: {e}')
                    print('Произошла ошибка при изменении статуса задачи.')
            elif key == 4:
                try:
                    view_tasks(task_works)
                except Exception as e:
                    logging.error(f'Ошибка при отображении задач: {e}')
                    print('Ошибка при загрузке списка задач.')
            elif key == 5:
                try:
                    task_works.save_tasks()
                    print('Данные успешно сохранены!')
                    flag = True
                except Exception as e:
                    logging.error(f'Ошибка при сохранении: {e}')
                    print('Ошибка при сохранении данных. Попробуйте еще раз.')
                    choice = input('Выйти без сохранения? (y/n): ')
                    if choice.lower() == 'y':
                        flag = True
            else:
                print('Неверный выбор. Пожалуйста, выберите пункт от 1 до 5.')
        except ValueError as e:
            logging.warning('Возможно вводить только целочисленные значения из списка...')
            print('Пожалуйста, введите число от 1 до 5.')
        except KeyboardInterrupt:
            print('\nПрограмма прервана пользователем.')
            try:
                task_works.save_tasks()
                print('Данные сохранены.')
            except:
                print('Не удалось сохранить данные.')
            break
        except Exception as e:
            logging.error(f'Неожиданная ошибка: {e}')
            print('Произошла неожиданная ошибка. Попробуйте еще раз.')



if __name__ == '__main__':
    main()