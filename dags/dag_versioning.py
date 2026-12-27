from airflow.sdk import dag, task

@dag(
    dag_id="versioned_dag",
)
def versioned_dag():

    @task
    def first_task():
        print("This is the first task")

    @task
    def second_task():
        print("This is the second task")

    @task
    def third_task():
        print("This is the third task.")

    @task
    def versioned_task():
        print("This is the versioned task.")


    # define the order of execution of tasks
    first = first_task()
    second = second_task()
    third = third_task()
    versioned = versioned_task()

    first >> second >> third >> versioned

# Instantiate the DAG
versioned_dag()