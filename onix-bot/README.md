# ONIX Bot

## Description
This Bot does the following tasks:
* Validates and check if its a correct ONIX Record.
* Extracts product records from the ONIX Record and check if a duplicate does exist on Open Library.
* Add records which do not exist to Open Library.

### General Scripts
- onixparser.py

### Data dependent Scripts
None

## Steps followed:
* Install requirements using pip with the following commands.
```
cd onix-bot/
pip install -r requirements.txt
```

* **Using a default file**: Run the following command to run the file on a test ONIX Record which can be found [here](https://storage.googleapis.com/support-kms-prod/SNP_EFDA74818D56F47DE13B6FF3520E468126FD_3285388_en_v2).

```bash
python onixparser.py
```

* **Using a custom ONIX File**: Run the following command to run the script on a custom file.
```bash
python onixparser.py <custom-file>.xml
```

### Reading large files

Use the iterator to process one product at a time. Consume it to the end to
detect malformed XML later in the file. Each product has its own XML tree,
so a missing field stays empty even if another product supplies it.
The existing `OnixFeedParser(filename).products` list still loads the whole
document.

```python
from onixparser import OnixFeedParser

for product in OnixFeedParser.iter_products("catalog.xml"):
    print(product.get_json)
```

Run the offline streaming tests from this directory with
`python -m unittest onixparser.TestProductStream`.

## Next Steps on ONIX Bot
1. Start with referencing the `old-onix-bot` directory present which has the earlier code from ONIX Bot.

## Issues for ONIX Bot
1. Use ONIX Reference Code List to parse and obtain Language Codes - [#19](https://github.com/internetarchive/openlibrary-bots/issues/19)
2. Add functionalities to ONIX Bot - [#12](https://github.com/internetarchive/openlibrary-bots/issues/12)
