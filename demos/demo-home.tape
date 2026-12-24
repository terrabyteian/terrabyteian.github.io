# The home page's recording: one session, from a marked repo to an applied plan.
# Recorded by scripts/record-text-demos.py, which adds Chapter and Exec to VHS.

# Mark everything except the modules that can't plan here and the slow ones.
Hide
Type "rug"
Enter
Sleep 2s
Type "*"
Sleep 200ms
Type "jjjjjjjjjjjjjj"
Space
Type "jjj"
Space
Type "jj"
Space
Type "j"
Space
Type "g"
Sleep 300ms
Show

Chapter plan
Sleep 1.2s
Type "p"
Wait+Screen@60s /✓18/
Sleep 1.5s

# Down to platform/deep-tree, and its plan in full
Chapter read
Type@110ms "jjjjjjjjj"
Sleep 600ms
Enter
Sleep 3s
Escape
Sleep 600ms

# Its state: mark one child module and plan only that
Chapter state
Type "s"
Sleep 1.8s
Type@90ms "jjjjjjjjjjjjjj"
Sleep 500ms
Space
Sleep 1.2s
Type "p"
Sleep 1.6s
Type "j"
Sleep 300ms
Escape
Sleep 1.5s

# An agent asks to apply a plan, two rows down. Nothing runs yet.
Chapter ask
Type@150ms "jj"
Sleep 700ms
Exec rug ctl apply "$(rug ctl modules --json | jq -r '.. | objects | select(.name? == "platform/networking") | .plan.id // empty')"
Wait+Screen@15s /1 request/
Sleep 1.6s
Type "o"
Sleep 3.2s

Chapter apply
Type "y"
Wait+Screen@30s /Apply complete/
Sleep 4s
