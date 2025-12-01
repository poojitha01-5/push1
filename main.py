import os
from agents.information_gatherer import create_information_gatherer_agent
from agents.analyzer import create_analyzer_agent

def main():
    """
    The main function of the MuseSense application.
    """
    print("Welcome to MuseSense™ — The Music Taste Analyzer AI.")

    # Check for API keys
    if "GOOGLE_API_KEY" not in os.environ or "SERPAPI_API_KEY" not in os.environ:
        print("Please set the GOOGLE_API_KEY and SERPAPI_API_KEY environment variables.")
        return

    # Create the agents
    information_gatherer = create_information_gatherer_agent()
    analyzer = create_analyzer_agent()

    while True:
        user_input = input("Please provide a list of 3–10 songs or artists to analyze (comma-separated): ")

        if not user_input:
            print("No input provided. Exiting.")
            break

        songs_or_artists = [item.strip() for item in user_input.split(",")]

        # Gather information for each song/artist
        gathered_information = []
        for item in songs_or_artists:
            print(f"Gathering information for: {item}...")
            result = information_gatherer.invoke({"input": item})
            gathered_information.append(result["output"])

        # Combine the gathered information
        combined_information = "\n".join(gathered_information)

        # Analyze the user's music taste
        print("Analyzing your music taste...")
        analysis_input = {
            "input": f"Analyze the following songs/artists: {user_input}\n\nHere is some information about them:\n{combined_information}",
        }
        analysis_result = analyzer.predict(input=analysis_input["input"])

        # Print the final analysis
        print("\n========= MuseSense™ Analysis =========\n")
        print(analysis_result)
        print("\n======================================\n")

        # Ask for follow-up
        follow_up = input("Do you have another question? (yes/no): ")
        if follow_up.lower() != "yes":
            break


if __name__ == "__main__":
    main()