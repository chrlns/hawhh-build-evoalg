En la forma básica del algoritmo, el conjunto de los nuevos hijos pasa a la población de la siguiente generación — de esta forma, ninguna solución de la generación parental "sobrevive". En los AE existe el concepto de **elitismo** (en inglés, *elitism*): la parte de la generación parental con la mayor aptitud se transfiere a la nueva generación **sin cambios** (correspondientemente, se generan menos hijos). Con ello se asegura que soluciones ya muy buenas no se pierdan.

:::figure{src="elitismus.svg" alt="Elitismo: el individuo más apto de la generación parental pasa a la siguiente generación sin cambios"}
:::

:::note{title="Por qué es necesario el elitismo"}
El elitismo es absolutamente necesario para que el AG converja con seguridad a una solución — de lo contrario, se comporta más como un "Random Walk".
:::

Los AG descritos aquí utilizan una **codificación directa**: el "genoma" codificado es también la solución en sí. En la naturaleza, los genes (genotipo) se transforman desde el ARN (ácido ribonucleico) en proteínas (fenotipo). Este principio también es conocido en los AG — p. ej. en la evolución de KNN, como se mostrará más adelante con el ejemplo del [algoritmo NEAT](04-05-neat-grundlagen.html).
