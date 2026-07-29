import json

def save_data(balance, transaction):
    data = {
        "balance": balance,
        "transaction": transaction
    }

    with open("saved/data.json", "w") as file:
        json.dump(data, file)


def load_data():
    try:
        with open("saved/data.json", "r") as file:
            data = json.load(file)

        return data["balance"], data["transaction"]
        
    except FileNotFoundError:
        return 0, []
    
    except json.JSONDecodeError:
        return 0, []
    
    except KeyError:
        return 0,