html = """
<DOCTYPE html>
<html>
<head>
    <title>My favourite brands</title>
</head>
<body>
    <h1>top 3 brands</h1>
    <ol>
        <L1>
            <p>Adidas</LI></p>
            <ing src="https://www.logotypes.dev/adidas" width="100">
        </L1>
        
        <L1>
            <p>Nike</LI></p>
            <img src="https://www.logotypes.dev/nike" width="100">
        </L1>
            <p>Reebok</LI></p>
            <img src="https://www.logotypes.dev/reebok" width="100">
            
    </ol>
    
</body>
</html>
"""

with open("02.brands.html", "w") as file:
    file.write(html)