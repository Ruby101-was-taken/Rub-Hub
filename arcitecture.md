base/directory
    option.json
    option.json


# option.json
{
    "name": "option 1",
    "desc": "this will do XYZ",
    "action": [
        {
        "LoadMenu": "Programs/Tool"
        }
    ],
    "index": 1 // order it should appear, if there are 2 the same, it will go alphabetical I would assume
}


loop through directory, find all jsons, read them, make menu options
more modular, doesn't require menu json tweaking and shit, also makes adding an option way easier

then add the ability to expand any menu!!!