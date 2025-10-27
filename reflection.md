
## Reflections

*Which issues were the easiest to fix, and which were the hardest? Why?*  
The easiest were probably having 2 lines between each function, adding docstrings for all functions, classes etc, and basic styling fixes. 

*Did the static analysis tools report any false positives? If so, describe one example.*  
As mentioned earlier, one of the warnings was that a line had more than 79 characters whereas mine had 81. I felt this was a false positive as sometimes, some lines need more and also, i had alot of indent in the beginning which were empty white spaces that contributed to the 81 characters, 

*How would you integrate static analysis tools into your actual software development
workflow? Consider continuous integration (CI) or local development practices.*  
The best way would be to include it in your build process. Then before deployment, if the pylint score is below a certain threshold, we can fail the deployment and ask the programmer to modify the code. Similarly bandit can be used to find crucial vulnerabilities. 

*What tangible improvements did you observe in the code quality, readability, or potential
robustness after applying the fixes?*  
After applying all the fixes I observed, my code now runs smoothly handling all errors and edge cases. Additionally it is so easy to read and understand my code now, thanks to all the formatting changes and the addition of docstrings for readability. 
