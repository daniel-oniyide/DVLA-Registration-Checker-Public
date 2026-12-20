<div align="center">

<h1>DVLA Registration Checker</h1>

<p>A Python-based command-line application designed to validate, analyse and generate UK vehicle registration numbers.</p>

</div>

<hr>

<h2>Overview</h2>

<p>The DVLA Registration Checker provides a menu-driven interface with five options:</p>

<ol>
    <li>Validate a registration number</li>
    <li>Determine the vehicle's age</li>
    <li>Identify the registration region</li>
    <li>Generate an example registration</li>
    <li>Exit the program</li>
</ol>

<p>The program uses a dictionary containing DVLA region codes and their corresponding registration regions. Each major feature is separated into its own Python module, improving readability, maintainability and code reusability.</p>

<h2>Features</h2>

<h3>Registration Validation</h3>

<p>Checks whether a registration number:</p>

<ul>
    <li>Contains seven characters</li>
    <li>Begins with a valid two-letter DVLA region code</li>
    <li>Contains two digits in the correct position</li>
    <li>Ends with three alphabetical characters</li>
</ul>

<h3>Vehicle Age Estimator</h3>

<ul>
    <li>Extracts the two-digit age identifier</li>
    <li>Uses modular arithmetic to determine the registration year</li>
    <li>Retrieves the current year dynamically using datetime</li>
    <li>Calculates the estimated age of the vehicle</li>
</ul>

<h3>Registration Region Identification</h3>

<ul>
    <li>Extracts the first two characters of the registration number</li>
    <li>Retrieves the corresponding registration region from a dictionary</li>
    <li>Uses dictionary lookups with an average time complexity of O(1)</li>
</ul>

<h3>Example Registration Generator</h3>

<p>Dynamically generates an example registration number by combining:</p>

<ul>
    <li>A randomly selected DVLA region code</li>
    <li>A randomly generated age identifier</li>
    <li>Three randomly selected uppercase letters</li>
</ul>

<h3>Input Validation and Navigation</h3>

<ul>
    <li>Handles invalid menu selections using exception handling</li>
    <li>Normalises user input using string methods</li>
    <li>Allows users to repeat an activity or return to the main menu</li>
    <li>Requests confirmation before exiting the program</li>
</ul>

<h2>Technologies Used</h2>

<table>
    <thead>
        <tr>
            <th>Technology</th>
            <th>Purpose</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Python 3</td>
            <td>Core programming language</td>
        </tr>
        <tr>
            <td><code>random</code></td>
            <td>Random registration generation</td>
        </tr>
        <tr>
            <td><code>datetime</code></td>
            <td>Dynamic date and year calculations</td>
        </tr>
        <tr>
            <td><code>string</code></td>
            <td>Accessing uppercase alphabetical characters</td>
        </tr>
        <tr>
            <td><code>time</code></td>
            <td>Introducing controlled execution delays</td>
        </tr>
    </tbody>
</table>

<p>All modules are included in the Python standard library. No external dependencies are required.</p>

<h2>Project Structure</h2>

<pre>
DVLA Registration Checker/
│
├── main.py
├── validate_licence.py
├── car_age.py
├── registration_city.py
├── licence_example_generator.py
├── dvla_regions.py
├── exit_function.py
├── exit_program.py
└── README.md
</pre>

<table>
    <thead>
        <tr>
            <th>File</th>
            <th>Responsibility</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><code>main.py</code></td>
            <td>Displays the main menu and executes selected functions</td>
        </tr>
        <tr>
            <td><code>validate_licence.py</code></td>
            <td>Validates registration numbers</td>
        </tr>
        <tr>
            <td><code>car_age.py</code></td>
            <td>Calculates the estimated vehicle age</td>
        </tr>
        <tr>
            <td><code>registration_city.py</code></td>
            <td>Identifies registration regions</td>
        </tr>
        <tr>
            <td><code>licence_example_generator.py</code></td>
            <td>Generates example registration numbers</td>
        </tr>
        <tr>
            <td><code>dvla_regions.py</code></td>
            <td>Stores DVLA region codes and corresponding locations</td>
        </tr>
        <tr>
            <td><code>exit_function.py</code></td>
            <td>Handles function repetition and menu navigation</td>
        </tr>
        <tr>
            <td><code>exit_program.py</code></td>
            <td>Handles program termination</td>
        </tr>
    </tbody>
</table>

<h2>How to Run</h2>

<ol>
    <li>Ensure Python 3 is installed.</li>
    <li>Download or clone the repository.</li>
    <li>Open the project directory in an IDE or terminal.</li>
    <li>Execute the main Python file:</li>
</ol>

<pre><code>python main.py</code></pre>

<h2>How to Use</h2>

<p>Upon execution, the program displays the following menu:</p>

<pre>
==============================
DVLA Registration Checker
==============================
1. Validate a registration number
2. Determine the vehicle's age
3. Identify the registration region
4. Generate an example registration
5. Exit program
==============================
</pre>

<p>Select an option between 1 and 5 and follow the corresponding prompts.</p>

<p>After completing an activity, users can select:</p>

<ul>
    <li><code>C</code> to continue the current activity</li>
    <li><code>M</code> to return to the main menu</li>
</ul>

<h2>Programming Concepts Demonstrated</h2>

<h3>Programming Fundamentals</h3>

<ul>
    <li>Variables and data types</li>
    <li>Arithmetic and comparison operators</li>
    <li>Modular arithmetic</li>
    <li>Conditional statements</li>
    <li>Boolean expressions</li>
    <li>For and while loops</li>
</ul>

<h3>Data Structures</h3>

<ul>
    <li>Lists</li>
    <li>Dictionaries</li>
    <li>Key-value pairs</li>
    <li>Dictionary unpacking using <code>**</code></li>
    <li>Dictionary creation using <code>dict.fromkeys()</code></li>
    <li>Dictionary-based function dispatch</li>
</ul>

<h3>String Manipulation</h3>

<ul>
    <li>String slicing</li>
    <li>String normalisation</li>
    <li>Formatted strings (f-strings)</li>
    <li>String concatenation</li>
    <li>The <code>join()</code> method</li>
</ul>

<h3>Modular Programming</h3>

<ul>
    <li>Functions and parameters</li>
    <li>Return values</li>
    <li>Function calls and the call stack</li>
    <li>Local variable scope</li>
    <li>Module imports</li>
    <li>The <code>if __name__ == "__main__"</code> condition</li>
    <li>Separation of responsibilities</li>
    <li>The DRY (Don't Repeat Yourself) principle</li>
</ul>

<h3>Error Handling and Validation</h3>

<ul>
    <li>Try and except statements</li>
    <li>Handling ValueError exceptions</li>
    <li>Input validation</li>
    <li>Controlled program navigation</li>
</ul>

<h3>Standard Library Functionality</h3>

<ul>
    <li>Random selection using <code>random.choice()</code></li>
    <li>Random integers using <code>random.randint()</code></li>
    <li>Multiple random selections using <code>random.choices()</code></li>
    <li>Dynamic date retrieval using <code>datetime</code></li>
    <li>Controlled execution delays using <code>time.sleep()</code></li>
</ul>

<h2>Limitations</h2>

<ul>
    <li>Supports the modern UK registration format introduced in September 2001</li>
    <li>Vehicle ages are estimates rather than exact calculations</li>
    <li>Personalised registrations may not accurately reflect a vehicle's age or registration region</li>
    <li>The registration generator currently uses a restricted range of age identifiers</li>
    <li>Generated registration numbers may contain prohibited characters</li>
    <li>Registration numbers are not verified against official DVLA records</li>
</ul>

<h2>Purpose</h2>

<p>This project was developed to strengthen my understanding of Python programming, problem-solving and software development.</p>

<p>Throughout development, I have progressively refactored the program to improve its efficiency, organisation, maintainability and user experience. This involved moving from a basic procedural implementation towards a modular application, whilst developing my understanding of more efficient programming techniques.</p>

<hr>

<div align="center">

<h2>Author</h2>

<p><strong>Daniel Oniyide</strong></p>

<p>T Level Digital Software Development Student<br>
Ada, National College for Digital Skills</p>

</div>
