class Candidate:
    def __init__(self, name):
        self.name = name
        self.votes = 0

    def add_vote(self):
        self.votes += 1

    def display(self):
        print(f"{self.name}: {self.votes} votes")


class VotingSystem:
    def __init__(self):
        self.candidates = []

    def add_candidate(self):
        name = input("enter candidate name: ")
        self.candidates.append(Candidate(name))
        print(f"candidate '{name}' added.\n")

    def vote(self):
        if not self.candidates:
            print("no candidates available.\n")
            return
        print("\n candidates")
        for idx, candidate in enumerate(self.candidates, start=1):
            print(f"{idx}. {candidate.name}")
        choice = int(input("enter candidate number to vote: "))
        if 1 <= choice <= len(self.candidates):
            self.candidates[choice - 1].add_vote()
            print(f"you voted for {self.candidates[choice - 1].name}\n")
        else:
            print("invalid choice!\n")

    def show_results(self):
        if not self.candidates:
            print("no candidates available.\n")
            return
        print("\n voting results")
        for candidate in self.candidates:
            candidate.display()
        print()


voting_system = VotingSystem()

while True:
    print("Voting System")
    print("1. Add Candidate")
    print("2. Vote")
    print("3. Show Results")
    print("4. Exit")

    choice = input("enter your choice: ")

    if choice == "1":
        voting_system.add_candidate()
    elif choice == "2":
        voting_system.vote()
    elif choice == "3":
        voting_system.show_results()
    elif choice == "4":
        print("exiting Voting System")
        break
    else:
        print("invalid choice\n")
