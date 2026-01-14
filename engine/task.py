import json
import os
import random
import string
from dataclasses import dataclass
from typing import Dict
from logger_cfg import setup_logger
logger = setup_logger(__name__)

@dataclass
class TaskFields:
    """
    Структура данных для хранения информации о задаче.
    """
    discr: str
    status: bool

class TaskWork:
    """
    Класс для управления списком задач с сохранением в JSON файл.
    """
    
    def __init__(self, path=None):
        """
        Инициализация менеджера задач.
        """
        self.path_file = path
        self.task_work: Dict[str, TaskFields] = {}
        self.load_task()

    def load_task(self):
        """
        Загрузить список задач из JSON файла.
        """
        if self.path_file is None:
            logger.warning('Путь к файлу не указан')
            return
            
        try:
            with open(self.path_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            if not isinstance(data, dict):
                logger.error('Неверный формат файла задач')
                return
                
            for key, value in data.items():
                if isinstance(value, dict) and 'discr' in value and 'status' in value:
                    self.task_work[key] = TaskFields(**value)
                else:
                    logger.warning(f'Пропущена задача с некорректными данными: {key}')
                    
            logger.info(f'Загружено {len(self.task_work)} задач из файла')
            
        except FileNotFoundError:
            logger.info(f'Файл {self.path_file} не найден. Будет создан новый файл.')
            self._create_empty_file()
        except json.JSONDecodeError as e:
            logger.error(f'Ошибка парсинга JSON: {e}')
            raise Exception('Файл задач поврежден')
        except PermissionError:
            logger.error(f'Нет прав для чтения файла {self.path_file}')
            raise Exception('Нет доступа к файлу задач')
        except Exception as e:
            logger.exception(f'Неожиданная ошибка при загрузке задач: {e}')
            raise

    def save_tasks(self):
        """
        Сохранить все задачи в JSON файл.
        """
        if self.path_file is None:
            logger.error('Путь к файлу не указан')
            raise Exception('Невозможно сохранить: не указан путь к файлу')
            
        try:
            with open(self.path_file, 'w', encoding='utf-8') as f:
                json.dump(
                    {key: val.__dict__ for key, val in self.task_work.items()},
                    f,
                    indent=2,
                    ensure_ascii=False
                )
            logger.info(f'Сохранено {len(self.task_work)} задач в файл')
            
        except PermissionError:
            logger.error(f'Нет прав для записи в файл {self.path_file}')
            raise Exception('Нет доступа для сохранения файла')
        except Exception as e:
            logger.exception(f'Неожиданная ошибка при сохранении: {e}')
            raise

    def add_task(self, d: str):
        """
        Добавить новую задачу в список.
        """
        if not isinstance(d, str):
            logger.error('Описание задачи должно быть строкой')
            raise TypeError('Описание задачи должно быть строкой')
            
        if not d or not d.strip():
            logger.error('Описание задачи не может быть пустым')
            raise ValueError('Описание задачи не может быть пустым')
            
        try:
            chars = string.ascii_letters + string.digits
            max_attempts = 100
            
            for _ in range(max_attempts):
                new_id = ''.join(random.choice(chars) for _ in range(8))
                if new_id not in self.task_work:
                    break
            else:
                logger.error('Не удалось сгенерировать уникальный ID')
                raise Exception('Ошибка генерации уникального ID')
            
            self.task_work[new_id] = TaskFields(discr=d.strip(), status=False)
            logger.info(f'Добавлена новая задача с ID: {new_id}')
            return new_id
            
        except Exception as e:
            logger.exception(f'Ошибка при добавлении задачи: {e}')
            raise

    def change_task(self, id: str):
        """
        Отметить задачу как выполненную.
        """
        if not isinstance(id, str):
            logger.error('ID задачи должен быть строкой')
            raise TypeError('ID задачи должен быть строкой')
            
        if not id or not id.strip():
            logger.error('ID задачи не может быть пустым')
            raise ValueError('ID задачи не может быть пустым')
            
        try:
            if id not in self.task_work:
                logger.warning(f'Задача с ID "{id}" не найдена')
                raise KeyError(f'Задача с ID "{id}" не найдена')
                
            old_status = self.task_work[id].status
            self.task_work[id].status = True
            
            if not old_status:
                logger.info(f'Статус задачи {id} изменен на "выполнена"')
            else:
                logger.info(f'Задача {id} уже была выполнена')
                
        except KeyError:
            raise
        except Exception as e:
            logger.exception(f'Ошибка при изменении статуса задачи {id}: {e}')
            raise

    def delete_task(self, id: str):
        """
        Удалить задачу из списка.
        """
        try:
            del self.task_work[id]
        except KeyError:
            logger.warning(f'[ID] "{id}" не найден при удалении из списка задач....')
            raise
    
    def get_task(self):
        """
        Получить отсортированный список всех задач.
        """
        try:
            return sorted(self.task_work.items(), key=lambda x: not x[1].status)
        except Exception as e:
            logger.exception('Произошла ошибка, обратитесь к оператору...')
            return {}
            
    def _create_empty_file(self):
        """
        Создать пустой JSON файл для задач.
        """
        try:
            os.makedirs(os.path.dirname(self.path_file), exist_ok=True)
            with open(self.path_file, 'w', encoding='utf-8') as f:
                json.dump({}, f)
            logger.info(f'Создан новый файл задач: {self.path_file}')
        except Exception as e:
            logger.error(f'Не удалось создать файл {self.path_file}: {e}')
            
