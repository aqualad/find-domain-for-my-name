## Find domain for my name
 - Small project to help me find a cool domain name based on my first and last name
 - The goal is to take a person's name and try find a Top Level Domain (TLD) that contains part of the name as a substring
 - The format of the final domain is basically `{first_name}{last_name}`, but we need to fit an `@` and a `.` somewhere in the middle while still producing a valid TLD
 - For example, if my name was `John Smith`, we would expect to get `johnsmi.th` as a suggestion

## Advanced Scenarios
 - Names that work with multiple TLDs
   - If my name was `Jay Hribar`, then both `jayhri.bar` and `jayhrib.ar` would be valid suggestions
 - First names with variants
   - With the name `Alexander Box`, we'd first search with the full name, which returns `alexander.box`
   - We can also search with other variants of the first name like `Alex` or `Al`, which gives us more results like `alex.box`, `ale.xbox`, and `al.box`
   - The same thing works in the other direction. If they enter their nickname `Alex`, then we should search for their full first name, in this case its `Alexander`
 - Optional middle name
   - There might be cases where including a middle name returns more results
   - We can try various combinations with the middle name, without it, just abbreviated to the first letter (`John David Doe`, `John Doe`, `John D Doe`)
   - Rule: Never use the full middle name when the first name is just an initial
 - Reordering the name
   - Instead of always searching `{first_name}{middle_name?}{last_name}`, try reordering the name to other common formats like `{last_name}{first_name}` or `{last_name}{first_name}{middle_name}`
   - The rule here is that the middle name never comes before the first name
 - Using Initials
   - We already have a scenario where we try using the middle initial instead of the full middle name, but we can do the same thing for the first name and possibly the last name
   - Formats like `{first_initial}{middle_initial?}{last_name}` and `{first_name}{last_initial}` are valid
     - The rule here is that the last initial never comes before the first name
   - For example, with the name `Brooklyn Keep Dodd` we could also try `bdodd`, `bkdodd`, and `brooklynd`.
   - When you combine this format with other formats used in this project, options like `doddb`, `doddbk`, and `doddbrookk` are valid
