"""The funniest one-line note you would stick somewhere.

Twelve sticky notes scored on: a named place it gets stuck,
a specific culprit, and a threat or confession that fits on
one square of paper.
"""

CANDIDATES = [
    "On the office fridge: 'Whoever ate my labeled yogurt — I hope your code reviews are as honest as you are.'",
    "On the bathroom mirror: 'Day 4 of pretending this haircut was a choice.'",
    "On the router: 'Do not unplug. The whole house is held together by this blinking light and spite.'",
    "On my laptop lid: 'This machine contains 47 tabs and zero of my intentions.'",
    "On the gym locker: 'You came here voluntarily. Remember that before you complain.'",
    "On the last slice of cake in the fridge: 'I licked this in my mind. Proceed with knowledge.'",
    "On the meeting room door: 'This meeting could have been a sticky note. This is the sticky note.'",
    "On the plant I keep forgetting: 'Blink twice if you need water. — Management'",
    "On the car dashboard: 'You are not lost. You are taking the scenic route at 8am on a Tuesday.'",
    "On my brother's door: 'Knock like you mean it. The last knock sounded like a rumor.'",
    "On the office microwave: 'Fish again and we will know. We will always know.'",
    "On the alarm clock: 'Snooze is just a subscription to being late, and you are on the premium plan.'",
]

PLACES = ("fridge", "mirror", "router", "laptop", "locker", "cake",
          "door", "plant", "dashboard", "microwave", "alarm")
PUNCH = ("hope", "pretending", "spite", "zero", "voluntarily", "licked",
         "could have been", "blink", "scenic", "rumor", "always know",
         "subscription")


def score(line):
    low = line.lower()
    points = 3 * sum(w in low for w in PLACES)
    points += 3 * sum(w in low for w in PUNCH)
    points += 2 if "'" in line else 0
    words = len(line.split())
    points -= abs(words - 20) // 6
    return points


def best():
    return max(CANDIDATES, key=score)


if __name__ == "__main__":
    print(best())
