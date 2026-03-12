import matplotlib.pyplot as plt

def create_chart(data):

    x = [f"Item {i+1}" for i in range(len(data))]
    y = data

    plt.figure()
    plt.bar(x, y)

    plt.title("Sales Chart")
    plt.xlabel("Items")
    plt.ylabel("Sales")

    file = "chart.png"
    plt.savefig(file)
    plt.close()

    return file