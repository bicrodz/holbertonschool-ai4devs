# Reflection on AI-Assisted Debugging

## Introduction
In this project I used Claude as a debugging assistant on six buggy snippets in Python, JavaScript and C. Claude wrote the snippets, diagnosed them and suggested the fixes. My part was to run everything on my Mac, compare the results with the expected output and report what went wrong. The opinions in this reflection are mine. I answered in Spanish, and Claude organized and translated my answers.

## AI Strengths
The AI found the cause of all six bugs, and every suggested fix passed its tests. For me, the easiest bug was the vowel counter (`bug6.py`), which only needed a missing colon. The hardest was the average grade of each student (`bug4.py`). Its error was clear, `ZeroDivisionError: division by zero`, but there were several ways to fix it. The AI tested three. Two of them printed `Marta: 0.0`, which looks like a real grade, and the chosen one printed `Marta: N/A`.

The AI also made me faster, and I learned more, because every fix came with an explanation of the cause.

## AI Weaknesses
The fixes were correct, but the AI made mistakes around them:

- It documented the error in `bug6.py` as `expected ':'`, but my Python 3.9 printed `invalid syntax`.
- It left the README out of the first commit.
- It gave me a command block that was cut off when I pasted it and left my terminal waiting.
- It told me that the fixed files already existed, but the next run answered `No such file or directory`.

From 1 to 10, my trust in the AI is a 7. It dropped two points after several corrections. The AI sounded just as confident when it was wrong as when it was right, so its tone was not a useful signal.

## Human Role
I had to step in whenever I did not see the correct result. The AI could not see my terminal, so it did not know that something had failed until I sent it the output. This happened with the Python version, with the blocked terminal and with the missing files. Knowing the expected result was essential, because bugs 1, 2 and 5 ran without any error message and simply printed a wrong answer.

There is also a limit in this experiment. The same AI wrote the bugs and solved them, so its perfect score does not prove that it would do as well with unknown code.

## Conclusion
I do not have experience working as a programmer yet, but I think AI would be an excellent tool for debugging and writing code. It was fast and it explained its reasoning. However, a trust level of 7 means that I still need to check its work. In a real project I would run every fix, compare it with the expected result and send the real output back to the AI. The AI can propose the answer, but a person has to confirm it.
