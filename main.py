"""Loaf Achieved: write the flour-dusted robot picture to /output/entry.png.
The picture was generated from the prompt assembled below (kept in code so
the recipe ships with the entry) and sits beside this file as loaf.png:
a true PNG, 1024x1024, under the contest's 1 MiB gate."""
import os, shutil, sys
STYLE = ["warm 3D animated film still", "square composition", "soft golden light"]
HERO = ["a tiny earnest kitchen robot", "round cream-colored body", "small apron"]
MESS = ["face and apron dusted white with flour", "lost a fight with a flour bag"]
FACE = ["one glowing amber eye squinting with pride", "other eye squeezed shut"]
LOAF = ["both arms hoisting a wooden board overhead",
        "a hilariously lopsided sourdough loaf sagging off one side"]
ROOM = ["cozy warm kitchen", "flour dust in the air", "gentle steam", "no text"]
GROUPS = [STYLE, HERO, MESS, FACE, LOAF, ROOM]

def join_parts(parts):
    """Join prompt fragments into one comma-separated sentence."""
    return ", ".join(part.strip() for part in parts if part.strip())

def build_prompt():
    """Assemble the generation prompt from its fragment groups, in order."""
    return ". ".join(join_parts(group) for group in GROUPS) + "."

def output_path():
    """The judge reads /output/entry.png; fall back beside this file locally."""
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

def main():
    print("prompt:", build_prompt())
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "loaf.png")
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    shutil.copyfile(source, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
