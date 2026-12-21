def run_timing():
  total_time = 0
  number_of_runs = 0
  answer = 0
  
  while True:
    a_run = input("How many kms did you run today?")
    
    if len(a_run) == 0:
        break
    
    number_of_runs += 1
    total_time = float(a_run)
  answer = total_time / number_of_runs
    
  print(f' Average of {answer}, over {number_of_runs} runs')
run_timing()

    