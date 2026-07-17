# bank-statement-parser
program built to parse SOCIETE GENERALE's statement PDF and make csv files out of it. It may work with other banks too.

This project was made to help me in my function of accounting for the "Comité Social et Économique" de DON'T NOD Entertainment. It is provided As-Is to help whoever needs to concatenate a lot of bank statement.

# How to use
## Dependencies
this project uses [uv](https://docs.astral.sh/uv/) to parse, update and package its dependencies. follow [uv's documentation](https://docs.astral.sh/uv/getting-started/installation/) for how to install uv.

## Run

you can download this repository and then execute the command line program.
however if you want to run it without downloading the repository, it's possible with :
```sh
uvx --from https://github.com/MadMcCrow/bank-statement-parser/releases/v0.1.0/download/bankstmt-0.1.0-py3-none-any.whl stm2csv -o [output].csv statement*.pdf
```

the main command works like this :
```sh
stm2csv -o [output].csv [statement1].pdf [statement2].pdf
```

It also supports wildcards :
```sh
stm2csv -o [output].csv statement*.pdf
```

# Library 
It may be imported as a library as `bankstmt`.

# Licence
This project is provided under the [MIT Licence](./LICENCE.md)
