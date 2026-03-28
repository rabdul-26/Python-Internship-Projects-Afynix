import requests
from bs4 import BeautifulSoup
import csv

URL = "https://realpython.github.io/fake-jobs/"


def scrape_jobs():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")

    jobs = []

    results = soup.find_all("div", class_="card-content")

    for job in results:
        title = job.find("h2").text.strip()
        company = job.find("h3").text.strip()
        location = job.find("p", class_="location").text.strip()

        jobs.append([title, company, location])

    return jobs


def save_to_csv(jobs):
    with open("jobs.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Company", "Location"])
        writer.writerows(jobs)

    print("Jobs saved to CSV!")


def search_jobs(jobs):
    keyword = input("Enter keyword: ").lower()

    for job in jobs:
        if keyword in job[0].lower():
            print(job)


def main():
    jobs = scrape_jobs()
    save_to_csv(jobs)

    while True:
        print("\n1. Search Jobs")
        print("2. Exit")

        choice = input("Choose: ")

        if choice == '1':
            search_jobs(jobs)
        elif choice == '2':
            break


if __name__ == "__main__":
    main()