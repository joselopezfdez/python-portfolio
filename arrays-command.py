# this are the commands for arrays I will be testing

jobs = ['mechanic', 'programmer', 'teacher', 'driver', 'nurse', 'police officer', 'firefighter']

# append
def append_job(job):
    jobs.append(job)
    return jobs

def remove_all():
    jobs.clear()
    return jobs

def copy_jobs():
    return jobs.copy()

def count_jobs(job):
    return jobs.count(job)

def extend_jobs(new_jobs):
    jobs.extend(new_jobs)
    return jobs

def print_index(job):
    if job in jobs:
        return jobs.index(job)
    else:
        return f"{job} not found in the list."

def insert_job(position, job):
    jobs.insert(position, job)
    return jobs

def length_of_jobs():
    return len(jobs)

def pop_job():
    if jobs:
        return jobs.pop()
    else:
        return "The list is empty."

def remove_job(job):
    if job in jobs:
        jobs.remove(job)
        return jobs
    else:
        return f"{job} not found in the list."

def reverse_jobs():
    jobs.reverse()
    return jobs

def sort_jobs():
    jobs.sort()
    return jobs

def exit():
    print("Exiting the program.")
    quit()



def menu():
    print("Choose an option:")
    print("1. Append a job")
    print("2. Remove all elements")
    print("3. Copy the list of jobs")
    print("4. Count the number of jobs")
    print("5. Extend the list with new jobs")
    print("6. Print the index")
    print("7. Insert a job at a specific position")
    print("8. Show the length of the list")
    print("9. Pop a job from the list")
    print("10. Remove a specific job")
    print("11. Reverse the list")
    print("12. Sort the list of jobs")
    print("13. Exit")

    userinput = int(input("Enter your choice (1-13): "))

    if userinput == 1:
        job = input("Enter the job to append: ")
        print(append_job(job))
    elif userinput == 2:
        print(remove_all())
    elif userinput == 3:
        print(copy_jobs())
    elif userinput == 4:
        job = input("Enter the job to count: ")
        print(count_jobs(job))
    elif userinput == 5:
        new_jobs = input("Enter new jobs separated by commas: ").split(',')
        new_jobs = [job.strip() for job in new_jobs]
        print(extend_jobs(new_jobs))
    elif userinput == 6:
        job = input("Enter the job to find the index: ")
        print(print_index(job))
    elif userinput == 7:
        position = int(input("Enter the position to insert the job: "))
        job = input("Enter the job to insert: ")
        print(insert_job(position, job))
    elif userinput == 8:
        print(length_of_jobs())
    elif userinput == 9:
        print(pop_job())
    elif userinput == 10:
        job = input("Enter the job to remove: ")
        print(remove_job(job))
    elif userinput == 11:
        print(reverse_jobs())
    elif userinput == 12:
        print(sort_jobs())
    elif userinput == 13:
        exit()
    else:
        print("Invalid choice. Please try again.")


if __name__ == "__main__":
    while True:
        menu()
