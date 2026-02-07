import requests
#function to get a random number
def getrandom():
    url= "https://www.randomnumberapi.com/api/v1.0/random"
    params={
        "min":min_value,
        "max":max_value,
        "count":1
    }
    try:
        #make a GET request
        response=requests.get(url,params=params,timeout=3)
        #check if the response was succesful
        if response.status_code==200:
            #display the random number
            random_Number=response.json()[0]
            print(f"Random number between {min_value} and {max_value}: {random_Number}")
        else:#request failed
            print("Failed to get a random numbber. Sorry!")
    except requests.exceptions.RequestException as e:
        print(f"An error occured: {e}")
#main function
def main():
    global min_value,max_value
    while True:
        print("Welcome to the random number generator")
        #user input
        min_value=int(input("Enter the minimum value:"))
        max_value=int(input("Enter the maximum value:"))
        #validate user input
        if min_value<max_value:
            #get a random number
            getrandom()
            #ask user if they want to generate another number
            choice=input("Do you want to generate another number? (yes/no):" ).lower()
            if choice!="yes":
                print("Thank you for using thr Random Number Generator. See ya later!! ")
                break
        else:
            print("Invalid input. Minimum should be less than the maximum value. Please try again")
if __name__=="__main__":
    main()