# Bowling score calculator
#
# rolls is a list of ints, each number is how many pins were knocked down
# a game has 10 frames
# in each frame you get up to 2 rolls
# strike  = all 10 pins on the first roll of the frame
#           score is 10 + the next 2 rolls
# spare   = 10 pins using both rolls of the frame
#           score is 10 + the next 1 roll
# otherwise the frame score is just the pins from the 2 rolls

import http.server
import json


# DO CODE HERE (AI GENERATED THE BOILERPLATE, BUT MAIN LOGIC IS HERE)
def calculate_score(rolls):
    # define the 2 counters
    score = 0
    first_index = 0

    # (interview hint) since frame is game, we would want to capture each snapshot, therefore iterate 10 times
    for frame in range(10):
        if rolls[first_index] == 10:
            # strike: this frame only used 1 roll
            # bonus is the next 2 rolls
            score = score + 10 + rolls[first_index + 1] + rolls[first_index + 2]
            first_index = first_index + 1
        elif rolls[first_index] + rolls[first_index + 1] == 10:
            # spare: bonus is the next 1 roll
            score = score + 10 + rolls[first_index + 2]
            first_index = first_index + 2
        else:
            # normal frame: just add the 2 rolls
            score = score + rolls[first_index] + rolls[first_index + 1]
            first_index = first_index + 2
    return score


# ----- web server part -----
# GET  /       gives back the index.html page
# POST /score  takes {"rolls": [...]} and gives back {"score": ...}

class BowlingHandler(http.server.BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            file = open("index.html", "rb")
            content = file.read()
            file.close()
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(content)
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == "/score":
            length = int(self.headers["Content-Length"])
            body = self.rfile.read(length)
            data = json.loads(body)
            rolls = data["rolls"]
            score = calculate_score(rolls)
            answer = json.dumps({"score": score})
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(answer.encode())
        else:
            self.send_response(404)
            self.end_headers()


if __name__ == "__main__":
    server = http.server.HTTPServer(("localhost", 8000), BowlingHandler)
    print("server running at http://localhost:8000")
    server.serve_forever()
