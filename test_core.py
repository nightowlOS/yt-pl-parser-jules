from core import get_playlist_video_ids, generate_summaries
import json

# This is the same playlist URL I tried to use before.
TEST_PLAYLIST_URL = "https://www.youtube.com/playlist?list=PL-osiE80TeTt2d9bfVyTiXJA-UTHn6WwU"

def run_test():
    """
    Runs a simple test of the core functionality.
    """
    print("--- Starting Core Functionality Test ---")

    print(f"\n[1/3] Fetching video IDs from playlist: {TEST_PLAYLIST_URL}")
    video_ids = get_playlist_video_ids(TEST_PLAYLIST_URL)

    if not video_ids:
        print("Error: Could not fetch video IDs. Test failed.")
        return

    print(f"Successfully fetched {len(video_ids)} video IDs.")
    # For the test, let's just use the first 3 videos to keep it quick.
    video_ids_subset = video_ids[:3]
    print(f"Processing the first {len(video_ids_subset)} videos...")

    print("\n[2/3] Generating summaries...")
    summaries = generate_summaries(video_ids_subset)

    if not summaries:
        print("Error: Could not generate summaries. Test failed.")
        return

    print("Successfully generated summaries.")

    print("\n[3/3] Verifying summary structure...")
    # Basic validation of the output
    all_good = True
    for i, summary in enumerate(summaries):
        print(f"\n--- Summary for Video {i+1} ---")
        print(json.dumps(summary, indent=2))
        if 'title' not in summary or ('error' not in summary and ('paragraph_summary' not in summary or 'bullet_summary' not in summary)):
            print(f"Error: Summary for video {i+1} has an invalid structure.")
            all_good = False

    if all_good:
        print("\n--- Test Passed: All summaries have the correct structure. ---")
    else:
        print("\n--- Test Failed: Some summaries had issues. ---")


if __name__ == "__main__":
    run_test()
