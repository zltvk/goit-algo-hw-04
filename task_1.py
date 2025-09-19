from pathlib import Path

def total_salary(path):
    salary_list = []
    try: 
        with open(Path(path), 'r') as file:
            salary_list = [(name, salary) for line in file for name, salary in [line.strip().split(',')]]
            counter = len(salary_list)

            if counter == 0:
                return 'У файлі нема даних для обробки!'

            total_salary = sum(float(salary) for _, salary in salary_list)
            return f'Загальна сума заробітної плати: {total_salary:.0f}, Середня заробітна плата: {total_salary//counter:.0f}'
    except Exception as e: 
        return f"The file is not valid!"
   
    

print(total_salary(r"./new_folder/salaries.txt"))