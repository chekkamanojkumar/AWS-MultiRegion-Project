
primary_region = "Mumbai"
secondary_region = "Singapore"

mumbai_status = False
singapore_status = True
def check_region():
    global primary_region

    if primary_region == "Mumbai" and not mumbai_status:
        if singapore_status:
            primary_region = "Singapore"
            print("Mumbai is DOWN!")
            print("Failover successful!")
            print("Active Region: Singapore")

    elif not singapore_status and not mumbai_status:
        print("Both regions are unavailable!")

    else:
        print("Active Region:", primary_region)

if __name__ == "__main__":
    check_region()
