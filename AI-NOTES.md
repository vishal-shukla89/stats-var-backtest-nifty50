# AI notes

## Tools I used and what for
- **Claude (Anthropic), in chat:** explained finance ideas (Nifty 50, returns, Value at Risk, backtesting) that were new to me; suggested project options; helped me plan the steps and the schedule; drafted starter code for my Jupyter notebook (data download and split, the score function, plots, gradient ascent, the slider dashboard, the single test cell); drafted the text of my notebook and my Overleaf paper; made the 2-page layout in LaTeX; drew the thumbnail; and drafted my video script. It also explained my results back to me.
- **Gemini Canvas:** built the interactive 4-slide deck (hosted on Google Sites) from my PDF and a small data file that I exported from my notebook. [Fill in the real tool name.]

## Which parts are my own work
- Choosing the question, the data source (Yahoo Finance) and the time split (train 2010 to 2021, locked test 2022 onward).
- Writing my guess before looking at any data: I was 66% sure the line would be crossed on more than 1% of test days. The guess was wrong (0.82%).
- Agreeing the decision rule (6 to 19 breaches consistent, 20 or more too many) before opening the test set.
- Running every cell myself, pasting back my outputs, and working through the plots and the dashboard.
- Opening the locked test set once, and writing up the conclusions.
- Reporting what did not work, including that my first test file was replaced by an accidental re-run of the download (before I looked at any test return), which I disclosed in my paper.

## How I checked the AI's work
- I checked the closed-form fit against scipy and against gradient ascent.
- I compared the interactive slides with my notebook using fixed test settings (for example, sigma = 0.60 gives 221 breaches and the maximum likelihood point gives a gap of 0).
- I read every number in the paper against my own printed outputs.
