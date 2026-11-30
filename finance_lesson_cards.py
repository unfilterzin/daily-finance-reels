"""Short voice lines and diagram labels for the 28 daily finance lessons."""

# Each lesson poses one question and gives three concrete actions.
LESSONS = {
    1: ("Where would you put your pocket money today?", [
        ("Fun", "Put some coins aside for a treat this week."),
        ("Dreams", "Save a few coins for something bigger, like a bicycle."),
        ("Kindness", "Keep a little for a gift or someone who needs help.")]),
    2: ("School shoes or a new game: which comes first?", [
        ("Need", "Start with the shoes you need for school."),
        ("Want", "Put the game on a wish list."),
        ("Wait", "Look again after two nights. Do you still want it?")]),
    3: ("Can the interest on your savings earn interest too?", [
        ("₹100", "Imagine saving one hundred rupees at ten percent interest each year."),
        ("₹110", "After one year, you have one hundred and ten rupees."),
        ("₹121", "Leave it there. Year two earns eleven rupees, including interest on interest.")]),
    4: ("Where do all those tiny game purchases add up?", [
        ("Count", "Add up what you spent on game coins last month."),
        ("Compare", "What else could that money have bought?"),
        ("Set a limit", "Pick your game budget before opening the store.")]),
    5: ("How do friends split snacks without an awkward conversation?", [
        ("Plan", "Agree on a snack budget before ordering."),
        ("Split", "Work out everyone's share when the bill arrives."),
        ("Switch", "Try a picnic next time and compare the cost.")]),
    6: ("Whose money are you spending when you tap your card?", [
        ("Debit", "A debit card spends money from your bank account."),
        ("Credit", "A credit card borrows money you must repay."),
        ("Repay", "Plan to pay the full statement balance by its due date.")]),
    7: ("What if a hundred rupees were a pizza to share?", [
        ("Needs", "In this example, fifty rupees cover things you need."),
        ("Wants", "Thirty rupees go towards things you enjoy."),
        ("Savings", "Save twenty rupees. Adjust the slices to fit your life.")]),
    8: ("Would you still buy it if the full price showed first?", [
        ("Add it up", "Add all instalments and fees to find the full price."),
        ("Check dates", "Put each payment date beside your other bills."),
        ("Decide", "If the total squeezes essentials, wait and save.")]),
    9: ("Your first salary just landed. What gets paid first?", [
        ("Essentials", "Set aside rent, groceries and your travel money."),
        ("Safety", "Check your health cover and leave room for savings."),
        ("Celebrate", "Choose one celebration treat that fits the money left.")]),
    10: ("What would pay for a broken laptop tomorrow?", [
        ("Count", "Add up a month of essential bills."),
        ("Build", "Start a separate pot and add what you can each payday."),
        ("Keep handy", "Keep emergency money somewhere safe and easy to reach.")]),
    11: ("How much of your last raise can you still see?", [
        ("Before", "Write down what you spent before the raise."),
        ("After", "Compare that amount with what you spend today."),
        ("Save some", "Move part of the difference into savings on payday.")]),
    12: ("What does starting a savings habit earlier give you?", [
        ("Start", "Choose a small amount you can save regularly."),
        ("Repeat", "Give each deposit time to earn alongside the earlier ones."),
        ("Automate", "Schedule a transfer you can afford each month.")]),
    13: ("What would each car cost beyond the showroom price?", [
        ("New car", "Write down the price, insurance and estimated running costs."),
        ("Used car", "Get an inspection and include likely repairs."),
        ("Compare", "Compare totals for the same number of years.")]),
    14: ("Which family expenses could insurance help cover?", [
        ("Income", "List the bills your family would face without your income."),
        ("Hospital", "Check what your health policy covers and excludes."),
        ("Review", "Compare those needs with your cover and its limits.")]),
    15: ("Which debt gets the extra money this month?", [
        ("Minimums", "Cover required payments on every debt first."),
        ("Smallest", "Clearing a small balance first can help you stay motivated."),
        ("Costliest", "Paying extra on the highest interest rate can save interest.")]),
    16: ("Can two cereal boxes turn shopping into a money lesson?", [
        ("Compare", "Compare the price for the same weight of cereal."),
        ("Choose", "Give your child a snack budget and let them choose."),
        ("Explain", "Ask what they gave up to afford their favourite.")]),
    17: ("When a big bill ends, where does that money go?", [
        ("Notice", "Write down which regular expense just ended."),
        ("Redirect", "Choose part of the freed-up money for retirement."),
        ("Review", "Balance extra savings with debts and essential bills.")]),
    18: ("How can you help with college while protecting your future?", [
        ("College", "List scholarships, course costs and ways to pay."),
        ("Retirement", "Work out what your own retirement savings need."),
        ("Balance", "Decide together what help your budget can sustain.")]),
    19: ("Will next year's grocery money be there when you need it?", [
        ("Soon", "List the withdrawals you expect to make soon."),
        ("Later", "Separate money for later from the next few bills."),
        ("Review", "Review the mix when bills, prices or plans change.")]),
    20: ("Which monthly charge would you miss if it stopped?", [
        ("Find", "Mark recurring charges on your last three bank statements."),
        ("Choose", "Check what you use and when each subscription renews."),
        ("Redirect", "Cancel unused extras and save the amount you free up.")]),
    21: ("How much can your savings pay you each month?", [
        ("Costs", "Add your monthly essentials and planned treats."),
        ("Income", "Subtract reliable income such as a pension."),
        ("Review", "Review the gap each year as savings and prices change.")]),
    22: ("Which doctor visits will you pay for yourself?", [
        ("Check", "Read what your health policy covers and excludes."),
        ("Estimate", "List regular checkups, medicines and your share of bills."),
        ("Set aside", "Keep a health pot for those expected costs.")]),
    23: ("Which retirement money will you need first?", [
        ("Soon", "Keep upcoming bills where you can reach the money."),
        ("Next", "Match later expenses with deposits that mature in time."),
        ("Later", "Review longer-term savings as your plans change.")]),
    24: ("A caller wants your bank code. What do you do?", [
        ("Pause", "Keep the code private and end the call."),
        ("Verify", "Contact your bank using its official app or card number."),
        ("Watch", "Check transaction alerts and report unfamiliar payments promptly.")]),
    25: ("Could you find every bill you need to pay this week?", [
        ("List", "List your bills, accounts and payment dates in one place."),
        ("Set up", "Set up reminders or automatic payments for regular bills."),
        ("Review", "Check the balance and review payments each month.")]),
    26: ("Could your family find the information they would need?", [
        ("Gather", "List accounts and where important documents are stored."),
        ("Review", "Check nominations and discuss your wishes with a qualified adviser."),
        ("Update", "Review your documents when your family circumstances change.")]),
    27: ("Can your budget make room for something you love?", [
        ("Cover bills", "Start with essentials and a cushion for surprises."),
        ("Choose joy", "Pick a hobby or outing you genuinely look forward to."),
        ("Set aside", "Set aside an amount you feel comfortable spending.")]),
    28: ("What money lesson do you want your grandchild to remember?", [
        ("Tell", "Tell the story of something you saved up to buy."),
        ("Try", "Pick a small saving goal and count progress together."),
        ("Listen", "Ask what they would save for and why.")]),
}

FOLLOW = "Save & share • Follow @finminlove for daily money magic from age 10 to 80!"


def lesson_for(topic):
    if topic["id"] in LESSONS:
        return LESSONS[topic["id"]]
    return topic["hook"], [(f"Step {i}", p) for i, p in enumerate(topic["points"], 1)]
