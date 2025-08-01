import pickle
import binascli

if __name__ == "__main__":
    serialized_result = binascli.unhexlify("80054B052E")

    result = pickle.loads(serialized_result)

    print(result)