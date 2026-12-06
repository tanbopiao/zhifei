from thefuck.utils import for_app


@for_app('sudo')
def match(command):
    return 'command not found: sudo' in command.output.lower()


def get_new_command(command):
    return u'su -c "{}"'.format(command.script.replace('"', '\\"').replace('sudo ', ''))


priority = 1200
