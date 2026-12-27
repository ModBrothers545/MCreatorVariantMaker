# MCreatorVariantMaker
© 2026 Your Name. This work is licensed under CC BY-NC 4.0.
To view a copy of this license, visit https://creativecommons.org/licenses/by-nc/4.0

This is a simple python project I made for automatic creation of element variants for the MCreator Minecraft mod maker.

# How to Use
In order to use this tool, you have to copy the contents of the dist folder into the MCreator workspace folder of you project.
While working in you project, run the .exe file after updating the proper helper files.
The workspace will need to be closed and reopened to see changes.

# Rule Files
Rule Files are the .json files under the RuleFiles folder and contain the modifications for a variant of that type. 
The rule files can be created by copying the element .mod.json file and stripping it down to only the tags and subtags that are edidted.
Replace the values of the tags with python expressions or a new value. Use backslashes to escape characters like \ or ".

# The Hierarchy File
The Hierarchy file contains the actual creation of the variants.
Make a tag for the source file.
Then put tags within that that have a key of the destinations file and a value of the rule file.
