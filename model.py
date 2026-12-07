import csv
import os


class VoteModel:
    """Manages candidate votes, voter IDs, and CSV file storage."""

    def __init__(self, filename: str = "votes.csv") -> None:
        """Set up the CSV filename and load previous votes."""
        self.__filename: str = filename
        self.__votes: dict[str, int] = {
            "Laurent": 0,
            "Kwasi": 0,
            "Jessica": 0
        }
        self.__voted_ids: list[str] = []
        self.load_votes()

    def get_vote_counts(self) -> dict[str, int]:
        """Return the current vote counts."""
        return self.__votes

    def get_total_votes(self) -> int:
        """Return the total number of votes cast."""
        return sum(self.__votes.values())

    """This checks if ID was already used."""
    def has_voted(self, voter_id: str) -> bool:
        return voter_id in self.__voted_ids

    def record_vote(self, voter_id: str, candidate: str) -> None:
        """Record a new vote and save it to the CSV file."""
        if candidate not in self.__votes:
            raise ValueError("Selected candidate is not valid.")
        if self.has_voted(voter_id):
            raise ValueError("This Voter ID has already voted.")

        self.__votes[candidate] += 1
        self.__voted_ids.append(voter_id)
        self.__save_vote_to_csv(voter_id, candidate)

    def __save_vote_to_csv(self, voter_id: str, candidate: str) -> None:
        """Append a single vote record to the CSV file."""
        file_exists: bool = os.path.isfile(self.__filename)
        with open(self.__filename, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["VoterID", "Candidate"])
            writer.writerow([voter_id, candidate])

    def load_votes(self) -> None:
        """Load existing votes from the CSV file if it exists."""
        if not os.path.isfile(self.__filename):
            return

        with open(self.__filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) < 2 or row[0] == "VoterID":
                    continue
                voter_id: str = row[0].strip()
                candidate: str = row[1].strip()
                if voter_id != "" and candidate in self.__votes:
                    self.__voted_ids.append(voter_id)
                    self.__votes[candidate] += 1