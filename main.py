"""Entry for make.fun bounty: u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab."""
import os
TEXT="My neighbor's toddler hid my left shoe in the freezer, and I only found it because the bag of peas was wearing it better than I ever had."
def main():
    assert 1<=len(TEXT)<=200
    out=os.environ.get("OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT)
if __name__=="__main__": main()
