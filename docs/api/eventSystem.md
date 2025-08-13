# lib.eventSystem

Simple sender-listener (pub-sub) pattern.

## class Sender
- register(listener, events=None): attach a callable; events can be a str, list, or tuple
- dispatch(event=None, msg=None): invoke listeners interested in event
- unregister(listener)

Example:
```python
from lib.eventSystem import Sender

events = Sender()

def my_listener(sender, event, msg):
    print('got', event, msg)

events.register(my_listener, events=('price',))
events.dispatch('price', {'symbol':'SPY','price':500})
```