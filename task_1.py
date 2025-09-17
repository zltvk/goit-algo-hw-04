from pathlib import Path

def total_salary(path):
    salary_list = []
    try: 
        with open(Path(path), 'r') as file:
            salary_list = [(name, salary) for line in file for name, salary in [line.strip().split(',')]]
            counter = len(salary_list)
            total_salary = sum(int(salary) for _, salary in salary_list)
            return f'Загальна сума заробітної плати: {total_salary}, Середня заробітна плата: {total_salary//counter}'
    except: 
        return f"The file is not valid!"
   
    

print(total_salary(r"./new_folder/salaries.txt"))