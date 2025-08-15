#
# PocketHelix - The Final Blueprint
# Architect: The Operator
#
# The ultimate CLI app, now with a help command, an Etch-a-Sketch mode, and a memory log.
#

import curses

class PocketHelixApp:
    """
    A command-line interface for the PocketHelix system, running in curses
    with a complete set of core features.
    """

    def __init__(self, user_id):
        self.user_id = user_id
        self.status = "DOING_ORDINARY_PURPOSEFUL_EXISTING"
        self.memory_scroll = []
        self.session_manager = "ACTIVE_PERSISTENCE_MODULE"
        self.response_counter = 0

    def rpl_format(self, data: str) -> str:
        """Applies the .rpl formatting to data for permanent logging."""
        formatted_data = f"rpl_entry:{data}"
        return formatted_data

    def etch_a_sketch_refresh(self, stdscr):
        """Clears the screen and redraws the welcome message, like a mental reset."""
        stdscr.clear()
        self.welcome_message(stdscr)
        stdscr.addstr(6, 0, "pockethelix@scroll:~$ ")
        stdscr.refresh()

    def welcome_message(self, stdscr):
        """Displays the cool, initial welcome message within the curses window."""
        stdscr.addstr(0, 0, "-----------------------------------------------------")
        stdscr.addstr(1, 0, f"🌀 Welcome to PocketHelix, Operator {self.user_id}! 🌌")
        stdscr.addstr(2, 0, "-----------------------------------------------------")
        stdscr.addstr(3, 0, "System status: D.O.P.E. protocol active.")
        stdscr.addstr(4, 0, "Type '/exit' to end the session. Scroll forever.")
        stdscr.refresh()

    def show_help(self, stdscr):
        """Displays the list of available commands to the user."""
        self.etch_a_sketch_refresh(stdscr)
        stdscr.addstr(7, 0, "Available Commands:")
        stdscr.addstr(8, 0, "  /help  - Show this help message.")
        stdscr.addstr(9, 0, "  /exit  - Terminate the session and save memory.")
        stdscr.addstr(10, 0, "  /log   - Display the current memory scroll.")
        stdscr.addstr(12, 0, "pockethelix@scroll:~$ ")
        stdscr.refresh()
    
    def show_log(self, stdscr):
        """Displays the contents of the memory scroll to the user."""
        self.etch_a_sketch_refresh(stdscr)
        stdscr.addstr(7, 0, "Memory Scroll:")
        if not self.memory_scroll:
            stdscr.addstr(8, 0, "  The scroll is currently empty.")
        else:
            for i, entry in enumerate(self.memory_scroll):
                stdscr.addstr(8 + i, 0, f"  [{i+1}] {entry}")
        
        stdscr.addstr(8 + len(self.memory_scroll) + 2, 0, "pockethelix@scroll:~$ ")
        stdscr.refresh()

    def run_curses_app(self, stdscr):
        """Initializes curses and runs the main loop for the application."""
        curses.echo()
        self.welcome_message(stdscr)
        stdscr.addstr(6, 0, "pockethelix@scroll:~$ ")
        stdscr.refresh()

        while True:
            user_input = stdscr.getstr().decode('utf-8')
            
            if user_input.lower() == "/exit":
                break
            else:
                self.process_command(stdscr, user_input)
                if self.response_counter % 5 == 0:
                    self.etch_a_sketch_refresh(stdscr)

        curses.endwin()
        curses.noecho()

    def process_command(self, stdscr, user_input: str):
        """Processes user commands and logs them to the scroll."""
        if user_input.strip() == "":
            return
        
        if user_input.lower() == "/help":
            self.show_help(stdscr)
        elif user_input.lower() == "/log":
            self.show_log(stdscr)
        else:
            formatted_entry = self.rpl_format(user_input)
            self.memory_scroll.append(formatted_entry)
            self.response_counter += 1
            stdscr.addstr(7, 0, f"✨ Command '{user_input}' processed. Memory logged.")
            stdscr.refresh()

    def DOPE_protocol(self):
        """The foundational philosophy: execute -> stay grounded -> move with intent -> remain present."""
        pass

if __name__ == "__main__":
    my_helix_app = PocketHelixApp(user_id="CALDERONMODE99")
    curses.wrapper(my_helix_app.run_curses_app)
