# Rule-Based AI Chatbot - Quick Reference & Test Guide

## 🎯 Quick Start
```bash
python rule_based_chatbot.py
```

---

## ✅ Test Cases - Copy & Paste

### Greetings
```
INPUT: hello
EXPECTED: Greeting response

INPUT: hi
EXPECTED: Greeting response

INPUT: good morning
EXPECTED: Greeting response
```

### Identity Questions
```
INPUT: who are you
EXPECTED: "I'm your DecodeLabs AI Assistant..."

INPUT: what is your name
EXPECTED: AI Assistant identity
```

### Help
```
INPUT: help
EXPECTED: List of capabilities

INPUT: can you help
EXPECTED: Help menu
```

### Projects
```
INPUT: tell me about project 1
EXPECTED: Project 1 description

INPUT: what is project 2
EXPECTED: "Project 2 will unlock..."

INPUT: project information
EXPECTED: Projects overview
```

### Company Info
```
INPUT: decodelabs
EXPECTED: Company description

INPUT: contact information
EXPECTED: Phone, email, website

INPUT: phone
EXPECTED: +91 89330 06408
```

### Exit Commands
```
INPUT: exit
EXPECTED: Goodbye message + program exits

INPUT: quit
EXPECTED: Goodbye message + program exits

INPUT: bye
EXPECTED: Goodbye message + program exits

INPUT: goodbye
EXPECTED: Goodbye message + program exits
```

### Affirmation/Denial
```
INPUT: yes
EXPECTED: Positive response

INPUT: no
EXPECTED: Understanding response
```

### Gratitude
```
INPUT: thanks
EXPECTED: "You're welcome!"

INPUT: thank you
EXPECTED: Appreciation response
```

### Personal Questions
```
INPUT: how are you
EXPECTED: "I'm functioning perfectly..."

INPUT: how are you doing
EXPECTED: Positive response
```

### Unknown Input
```
INPUT: xyz123
EXPECTED: Default response asking to clarify

INPUT: random gibberish
EXPECTED: "I don't have a specific response for that yet..."
```

---

## 🐛 Edge Cases to Test

### Empty Input
```
INPUT: [press Enter without typing]
EXPECTED: "Please say something!"
```

### Case Insensitivity
```
INPUT: HELLO
EXPECTED: Greeting response (same as "hello")

INPUT: ExIt
EXPECTED: Exit program
```

### Extra Spaces
```
INPUT: "   hello   "
EXPECTED: Greeting response (spaces stripped)

INPUT: "  exit  "
EXPECTED: Program exits (spaces stripped)
```

### Mixed Case
```
INPUT: HeLLo
EXPECTED: Greeting

INPUT: ThAnKs FoR tHe HeLP
EXPECTED: Gratitude response
```

---

## 📋 Verification Checklist

Run through these before marking complete:

```
REQUIREMENT VERIFICATION:
[ ] Does the chatbot START without errors?
[ ] Does it GREET properly (hello, hi, hey)?
[ ] Does it HANDLE EXIT COMMANDS (exit, quit, bye)?
[ ] Does it USE IF-ELSE LOGIC? (Check code structure)
[ ] Does it RUN IN CONTINUOUS LOOP? (Keep asking for input)
[ ] Does it EXIT CLEANLY? (Show goodbye message)

QUALITY CHECKS:
[ ] No crashes on empty input
[ ] No crashes on unknown input
[ ] Handles CTRL+C gracefully
[ ] Case-insensitive input handling
[ ] Extra spaces handled
[ ] Error messages are helpful
[ ] User experience is smooth

FEATURE COMPLETENESS:
[ ] Greetings working
[ ] Identity questions answered
[ ] Help system functional
[ ] Project info available
[ ] Company contact info provided
[ ] Exit system working
[ ] Default responses for unknowns
```

---

## 🎯 Command Reference

### Quick Chat Examples

**Example 1: Quick Greeting**
```
You: hello
Bot: Hello! Welcome to DecodeLabs AI. How can I assist you today? 🤖

You: who are you
Bot: I'm your DecodeLabs AI Assistant, powered by rule-based logic. Nice to meet you!

You: exit
Bot: Thank you for chatting with me! 👋
```

**Example 2: Project Information**
```
You: help
Bot: I can help you with:
     • General questions
     • Project information
     • AI concepts
     • DecodeLabs details
     What would you like to know?

You: project 1
Bot: Project 1: Rule-Based AI Chatbot - Your foundation in control flow and decision-making logic. You're currently working on this!

You: quit
Bot: Thank you for chatting with me! 👋
```

**Example 3: Contact Information**
```
You: contact me
Bot: 📞 Phone: +91 89330 06408
     📧 Email: decodelabs.tech@gmail.com
     🌐 Website: www.decodelabs.tech

You: bye
Bot: Thank you for chatting with me! 👋
```

---

## 🚀 Enhancement Testing

After adding enhancements, test:

```
INPUT: [your new custom input]
EXPECTED: [your new custom response]

INPUT: [variation of your custom input]
EXPECTED: [should also work]
```

---

## 📊 Performance Expectations

- **Response Time:** Instant (< 1 second)
- **Memory Usage:** Minimal (< 5MB)
- **Stability:** No crashes on any input
- **User Experience:** Smooth, responsive

---

## ❓ Troubleshooting

### Issue: "Python not found"
```bash
# Try:
python3 rule_based_chatbot.py
```

### Issue: Chatbot doesn't respond
```
Make sure you:
- Type something and press ENTER
- Don't leave input blank
- Check for typos in input
```

### Issue: Exit command doesn't work
```
Try:
- "exit"
- "quit"  
- "bye"
- "goodbye"
Or press Ctrl+C
```

### Issue: Program crashes
```
Report with:
- The exact input you typed
- The error message shown
- Your Python version (python --version)
```

---

## ✨ Success Metrics

Your chatbot is successful when:
- ✓ Runs continuously until "exit" is typed
- ✓ Responds to all greetings appropriately
- ✓ Never crashes on invalid input
- ✓ Uses clear if-else logic
- ✓ Provides helpful default responses
- ✓ Handles edge cases (empty, spaces, caps)

---

## 📞 Need Help?

**DecodeLabs Support:**
- 📞 Phone: +91 89330 06408
- ✉ Email: decodelabs.tech@gmail.com
- 🌐 Website: www.decodelabs.tech
- 📍 Location: Greater Lucknow, India

---

## 📝 Submission Notes

When you're ready to submit:
1. Save your `rule_based_chatbot.py` file
2. Run through the test cases above
3. Document any enhancements you made
4. Note what you learned
5. Take a screenshot of it running (optional)
6. Submit to DecodeLabs with confidence! 🚀

---

**You're building the future of AI. One rule at a time. Let's go! 💪**
