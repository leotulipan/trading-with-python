# lib.logger

Configures and returns a logging instance.

## getLogger(name='twp', level=ENV_TWP_LOGLEVEL or DEBUG, format='%(asctime)s %(levelname)s [%(name)s]  %(message)s', datefmt='%d-%b-%y %H:%M:%S')
```python
from lib import logger
log = logger.getLogger('myapp')
log.info('hello')
```
Environment variable: `TWP_LOGLEVEL` controls default level.