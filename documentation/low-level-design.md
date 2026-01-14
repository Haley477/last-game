# Low-level Design
## Product Backlog

Each of the 3 development sprints has already been planned for general tickets and tasks for
members of various teams to complete. While these plans may be shifted as development commences,
this provides a solid starting point into having a viable product finished in time.

More in-depth items can be found on the Last Game
[Issue tracker](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/).

### Sprint 2 (First Development Sprint)

* [Bring In the LLM](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/9)
  * Design and streamline a system where a Server machine can easily retrieve and host our LLM
  * This would include adding instructions to ensure anyone can do it
  * (Stretch goal) Automate the onboarding process so a Server developer only needs to execute
    a shell script
    * Meaning, the developer only needs to type `./script.sh` or `./script.py`, etc.
* [Server-LLM Comms](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/11)
  * As an extension of Issue #9, set up communications between the Server itself (the code running
    on the Server) and the LLM (which will also be hosted on the server)
  * This can be done in any way that is reasonable, including via port forwarding or multithreading
* [Client-Server Comms](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/10)
  * Set up communications between the Client and Server machines
  * The Client will be using Python's `requests` library for simplicity
  * Ensure the communications are encrypted via HTTPS or other method
* [Design Tutorial](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/31)
  * Design (not implement) the starting level, which will be consistent in any playthrough
  * Starting level will have a basic tutorial as well as a simple questionaire to get user
    game preferences
  * Determine what questions to ask and how the tutorial should be laid out
* [Basic Game Engine](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/13)
  * Create the basic PyGame engine that will power the rest of the game
  * This will need to do nothing more than just be able to draw images and text to the screen
* [Move the PC](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/24)
  * Implement a way for the character to be moved around by player input
    * This may take the form of direction keys, mouse clicking, etc.
  * Implement a way for the PC to collide with objects, so it can't just move wherever it wants
  * (Stretch goal) Implement a way to determine if the PC is "about" to collide with an object
    (such as an item or NPC), and design a way to interact with that object
    * If this feature is not implemented in Sprint 2, it will be moved to Sprint 3 in a separate
      ticket
* [Inventory](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/36)
  * Implement a basic inventory system that can store a limited number of Item objects
    * This includes an `add(item)` and `remove(id)` function
  * Validate that an added item is an Item subclass
* [UI - Character & World](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/23)
  * Design the base character and world, to have a baseline for other test development
    (and for if we are unable to implement AI-generated art in Sprints 3-4)
* [UI - Text/Status Box](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/22)
  * Design the visuals for the text/status box, including size, fonts, colors, etc.
* [UI - Inventory](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/16)
  * Design how the user's inventory might look, including spaces for both item images and names,
    and areas to Equip items
  * Design how the user might view an item's details and use the item
* [Generate Dungeons](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/18)
  * Implement a function that can procedurally generate a dungeon of sorts
  * As discussed, this will most likely take the form of a pathfinder from a start location,
    where each element in a 2D grid represents a wall/barrier, pathway, room, etc.
* [User Input - Mouse](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/15)
  * Implement a system that can detect user input, including cursor position and primary mouse
    buttons
* [User Input - Text](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/14)
  * Implement a system that can take user input via keyboard, up to a maximum number of
    characters (e.g., 2048)

### Sprint 3 (Second Development Sprint)

* [Tutorial - Probing](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/33)
  * Implement the tutorial Questionaire as defined in Issue #31
  * Preferences will be preserved clientside (until saving/loading is implemented) and sent
    alongside any server request for consistency
* [Tutorial - Dungeon](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/32)
  * Implement the basic tutorial dungeon layout as defined in Issue #31
  * This will be preset, but will not be very expansive; aimed mainly at giving the user a
    consistent view of how to control the game
* [Talk to NPCs](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/21)
  * Implement a function for the Client that prompts the user for text input, requests a response
    from the Server (via LLM), and receives said response
  * The Server should handle prompt adjustment, to avoid prompt injections unforeseen by the
    Client (such as a user who has hijacked the connection)
  * (Stretch goal) Incorporate the talking system into the game Text/Status Box
    * If this is not done in time, it will be moved to Sprint 4 in a separate ticket
* [Screen User Input](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/12)
  * Expand Server functionality so that when it receives a Client request for something from the
    LLM, it modifies the prompt such that prompt injection is effectively impossible
  * As discussed, this will take the form of something such as a randomly-generated key that will
    be used in the AI's instruction for when the prompt is ended
    * If Issue #14 was successful, the input should not exceed a certain length, which should keep
      text bounds within acceptable limits
* [Sprites - Generate](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/29)
  * Insert additional AI capabilities to generate imagery
  * Implement a Server function to make an image request and return the generated data
  * This will possibly require a second LLM for efficiency; if so, the ticket will be split
    to 2 people
* [Item Crafting](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/20)
  * Implement a function for the Client that takes some Item objects, requests a response from the
    Server (via LLM), and validates said response before returning
  * For now, as long as the response is valid, it is the accepted result of crafting
    * In the future, this will be adjusted to check against user input as well
  * (Stretch goal) Incorporate the crafting system into the game using the design from Issue #19, 
    and request user input for extra validation
    * If this is not done in time, it will be moved to Sprint 4 in a separate ticket
* [UI - Crafting System](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/19)
  * Design (not implement) the crafting system in a way that is appealing and understandable
  * Implement a way for items to be selected for the Crafting System
    * This may take the form of clicking, dragging, or other input
* [UI - Minimap](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/17)
  * Design how the minimap (which shows the entire dungeon or area, as far as the player has
    explored) will look for each element (including walls, pathways, rooms, etc.)
  * This will likely take the form of ASCII art for now, but anything is possible
* [User Login](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/34)
  * Implement a way for users to log in with pre-created accounts, and to stay logged in
  * A token or other identifier will be stored with the Client so the Server recognizes
    subsequent requests from the same user
  * Neither the Client nor the Server should store the user's password anywhere after logging in
  * **Note:** This task does **not** include the ability to create an account (which is covered in
    Issue #35), but it may be included as a Stretch goal.

### Sprint 4 (Last Development Sprint)

* [Sprites - Retrieve (Client)](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/30)
  * Based on the results from Issue #29, the Server should now be able to generate and return
    an image
  * Implement a way for the client to retrieve a few preset images
  * (Stretch goal) Any sprite can be generated, based on the object's description
* [UI - Battle System](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/28)
  * Design the user interface for a battle system, including where/how to display the enemy and
    the user's possible actions
* [Battle - Fight](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/26)
  * Implement a basic battle system that allows the player to Fight, dealing and receiving damage
    accordingly
  * (Stretch goal) [Battle - Flight](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/27)
    * Expand the battle system to allow for other actions to be taken, such as fleeing or
      talking
* [Save & Load](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/25)
  * Implement a way to save & load a game
  * Implement a `serialize()` and `deserialize(str)` method for each class, that turns an instance
    into a string of text, or reverse
  * (Stretch goal) Save & load slots to/from the Server using the user's login information
* [User Creation](https://gitlab.cs.usu.edu/cs3450-team0/last-game/-/issues/35)
  * Implement a way for a user to create an account from the Client, checking password requirements
    and ensuring the email is unused before creation
  * Only the email and a (at least) 5-times-hashed version of the password will be saved;
    other information may be requested on account creation, but no personal information will be
    saved

## Platform
Hardware, OS and software tech stack are chosen; the team's design rationale are explained

### Front End
- Programming Language: Python
    - We chose Python as the programming language for this project for a number of reasons. For one, Python has a lot of external libraries that can help us with generating graphics and handling user input for a game, as well as libraries that help us request from an external server
- Framework: PyGame, requests library
    - We chose to use PyGame for the game portion of our project. PyGame is very flexible, and allows for us to handle user input, simple graphics generation, and image loading in a very simplistic manner. Since Last Game is supposed to be anything the user could dream of, we wanted a framework that could help us generate a changing product.
    - We chose to use the requests library for requesting data from our server. Requests is a very small library that simplifies the process of requesting from an HTTP server, so we figured it would be perfect for requesting and receiving the core data needed for our game.

### Back End
- Programming Language: Python
    - We chose Python for the backend because of its proficiency in both AI communication and backend servers. Python pairs very well with Django to make a good backend server. Python is also the best option to communicate with most large language models, so we figured it would be best for this situation.
- Framework: Django
    - To add: reasoning

### LLM Integration  
- We are using GroqCloud for our backend LLM processing. 
  - After some testing, running a 70B (70 billion parameters) model, which is necessary for certain tasks requiring accurate results, takes too long to process locally. 
- The primary model we are using is Llama-3.3-70B-SpecDec, chosen for its quick and efficient responses. 
- We will also utilize other models like Mistral and Llama for different tasks as needed. 
- GroqCloud's API call limit is extremely high, allowing us to process a large volume of requests efficiently without having to pay for excessive usage. 
- In the future, once the game is more developed and we can afford proper hardware, we aim to implement our own LLMs within our backend framework to support a 70B parameter model. 

#### Text-to-Image Generation  
- GroqCloud does not provide text-to-image generation, so we will need to implement our own LLM on the backend for this purpose.
- Our plan is to integrate this functionality within the Django backend, downloading a large model to use on our own computer, which will handle image generation. 
  - This means the image generation will be slow, but if we generate all required assets during level loading, it should not impact gameplay significantly.  
  - We may also use a smaller (less parameter-heavy) model for quicker generation. 
- This will allow us to generate dynamic visuals directly within the game. 

#### API Deployment Strategy  
- Initially, GroqCloud's API will be accessed directly from the game and front-end while our backend is still under development. 
- This approach ensures we can quickly prototype and integrate LLM capabilities without backend bottlenecks. 
- Once our backend is more mature, we will migrate API requests through it, providing better control, caching, and optimizations. 

#### LLM Call Structure  
- The LLM calls will take in specific inputs, such as:
  - NPC description: Background, personality, and traits.
  - User text: Dialogue or interaction prompt from the player.
- Based on the input, the system will determine the best-suited API call, such as a dialogue-optimized model or a general LLM.
- The response will be formatted as either:
  - A JSON-formatted string if structured output is needed.
  - A plain string for direct dialogue responses. 
- This structure ensures flexibility, allowing different AI models to be used based on context while keeping responses consistent for game integration. 

## System Architecture

### Security
- For Code Injections:
  - Have a function that takes the user input to the ai.
    - Converts input to a string.
    - Ignores punctuation except period and exclamation point.
    - Feeds input into ai to make sure that it's not asking the ai to run any code.
- Login security will be added in the next version of the game, for now the user's info will be stored to the client/to the individual user's game and not into the server or into any database.

### Performance Considerations

- One potential bottleneck is the communication with our large language model. LLMs generally take a good amount of time to communicate with, especially with more complex prompts. We will do several things to mitigate the waiting process: 
    - Phase one: We will use the online LLM hosting server groqcloud, which is known as one of the fastest LLM hosting interfaces you can use. This should give us a speed boost as compared to using other AI hosting services. 
    - Phase two: We will download the LLM and host it on our own local server rather than an online server, which should speed up some of the wait times by having less requests coming through. For phase one, we will simply be hosting the server off a team member's computer. But in future phases, we will consider getting a dedicated server to handle the increased number of requests we may be recieving
    - We will also prioritize when we request from the LLM.We will try to generate as much information as we can when the user loads into the dungeon. While the user may have to wait a few minutes to get into their world, this will speed up the process of their actual gameplay, with much less bottlenecks. As part of the loading process, the LLM will generate:
        - The story of the game 
        - The color scheme of the graphics 
        - The placement of NPCs, enemies, and items within the level that was generated by the level generation algorithm
        - The background and the first line of dialogue of any NPC that has been generated
        - The stats and abilities of any enemy that has been generated. Generally, we'll try to keep most enemies pretty similar in phase one, with maybe only a few varying differences between them
        - The names, characteristics, and abilities of any item that has been generated
    -   Doing these ensures that the user experiences as few delays as possible. The main waiting periods for the LLM during gameplay will come when the user speaks to an NPC, when an item is crafted, and when new portions of a level need to be generated. 

### UML Class Diagrams

![UML Class Diagram](../images/model-diagram.png)
#### Classes and Interactions
- Some characteristics are proceduraly made and some are AI made. For procedural attributes, they will be marked with a (Pro), for AI (AI), otherwise the player is responsible. If both included then its a combination of the two.

- **User** (v 2.0)
  - ID - (Primary Key)
  - Name
  - Password
  - Type - (Player, Admin)
  - Save Slot(s)
  - Functions :
    - A User is a version 2.0 concept which only applies when a database is being used to save past games of users. Once intergrated, the User would be pulled from the database after logging in. After which the following functionality would arise:
    - Methods :
      - get_saves() - returns some indicator of free slots for saves(3 total), and gives the save slot object to be loaded
      - load_save(saveSlot) - loads in the save slot given and starts up the game where left off
- **Identity** - class parent just for informative use
  - Name
  - Description
  - ID
    - Functions : 
      - Methods :
        - get_info() - for displaing general inforamtion about the object, can be used for AI too
- **Player(Identity)**
  - Inventory - Array of items, only for player
  - Equipment - Array of items, only for player, only certain items
  - Stats - (AI) Health and Attack + AI stats
    - Stat Dictionary - key pair value 
    - Stat Context - Explains what the above stat is used for and is given to AI, (e.g.: "energy":"used when perfroming an exhausting action, or to heal.")
  - Functions :
    - Methods :
      - pick_up_item(Item) - adds an item to the inventory, first checking if full or not
      - equip_item(Item) - checks if item is equipable then adds it to the equipment array pushing stats accordinly, swapping items in the same slot
      - use_item(Item) - checks if item is usable then pushes stats accordingly and does other functions accordingly
      - drop_item(Item) - removes an item from inventory or equipment and puts it on the ground/map
      - craft_item(Item array) - removes said items and returns what the AI gives back into inventory if not full, else puts on ground
      - get_stats() - return the stat dictionary and stat context for AI use
      - get_inventory() - return all the get_info() calls on each item in inventroy as one string
    - Construction :
      - The Player will be given a health and attack stat always but then the AI will contextually decide the rest of the starting stats that relate to the level theme.
      - These stats can be sent to the AI for context when generating items so it know what stats to alter 
- **Map(Identity)**
  - Dimensions - (Pro) (x size y size) 
  - Room Locations - (Pro) 
  - Player Location 
  - Functions :
    - Methods :
      - move_player(dir) - changes the player location and acts accordingly to where the player moved. IF entered a room, indicate and reveal, etc
      - in_room() - return room object if player is in room otherwise null
      - some functions that are just for map intialization
    - Construction :
      - Uses linkedlist algorithm to make paths by branching around from a given location until no valid spots
      - Room objects randomly placed in path locations correpsonding to the size of the map. Rooms could be initalized by the AI then or upon entering if the previous method is performance heavy 
  
- **Item(Identity)** (Could be child of a class with Object )
  - actions - (AI) Json strucutes that allow for dynamic item usage (e.g.: actions:{"attack":{"effect":{"stat":{"health":-4}}, "message":"You attack'}})
  - Functions :
    - Methods : 
      - use_item((npc or player), action, input) - this takes the person the action is being done with, and the action, and the input, to then change stats, displaym messages, etc 
- **NPC(Identity)**
 
  - Stats - (AI)
  - Friendly - (AI) Whether the NPC triggers a battle or not 
  - location - (AI) where the NPC stands in the room 
  - Functions :
    - Methods :
      - get_dialog(playerText) - sends to LLM server a json like structure with player text and other needed context and returns the NPCs response text
      - get_attack() - returns the amount of damage the NPC did given certain stats
   
- **Room(Identity)**
  - Dimensions - (Pro) (x size y size)
  - Objects - (AI) Things in room enviroment (e.g.: Healing Fountain)
  - Player Location - x and y 
  - NPCs - (AI)
  - Items 
  - Functions :
    - Methods : 
      - place_item(item) - when a player drops an item it places it on the floor for the corresponding spot
    - Construction :
      - The room object takes all the given list of items, objects, and npcs and places them in its 2d grid locations 
- **Object(Identity)**
   - location - (AI) where it is in the room 
   - Interactons - (AI) - just like Item but handles different action types
   - Functions
    - Methods : 
      - get_info() - display info
      - Interact (player, action, input) - reacts according to players action type and input -- Interact(player, "touch", Key)

  ### AI API Calls :
    - get_response(player_text, npc.get_info(), map.get_info()) - given some context about the npc and world, give back a response to user text
    - get_item(player.stats, map.get_info()) - given some conext about what stats the player has and the world, give an item json block for item creating
    - get_npc(player.get_inventory(), map.get_info()) - given some context about what the player has and the world, give json block for an npc creation
    - get_room(map.get_info()) given some context about the world, give json for a room object, this wont make NPCS but will indciate that a NPC should be made in this room
    - get_object(map.get_info(), room_info) - objects will probably only be made once a room is made and needs one, so get context about the world and the newly made room then return object json  
### UML Sequence Diagrams

## User Interface

![Gameplay Concept Art](../images/gameplay-concept.png)
- This is the design we have for the User Interface of the game. The game will default to the gray and white color scheme shown above, but will change its color scheme based off the theme/story for the game chosen.
  - This can be done by asking our LLM something like this: "What are three colors (formatted in (R,G,B)) that can be used in a game to represent a midieval environment?
- The button in the top right will be used to open the pause menu, which will have the option for the user to save and quit the game and enter settings.

## Maintainability 
The design anticipates many years of future upkeep and measures are taken to ease the maintenance burden
- We've taken a lot of precautions in our design to ensure that future maintenance and upgrades can be done easily
  - For example, we've included a server in phase one of the project. Even though we communicate with the LLM through an API in this phase, including the base structure for a server ensures that we can add our own LLM later on. It also helps us to implement more complex saving and user systems later on, without having to refactor a lot of code.
  - The simplicity of our project's structure, as well as some of the components we've made in preparation (such as the server) will help us to ease our maintenance burden, by making maintenance simple for anyone to grasp.
- This project has many potential upgrades in its future. These include in no particular order:
  - Creating a user authentication system, allowing user's to save their games on the server
  - Putting our own LLM on our own server
  - Taking precautions to keep our AI from 'hallucinations', which will help to keep the player's game world more consistent for them.
    - This can be helpful in making the storylines in the game more consistent for the player. As well as keeping the items and weapons more balanced in the game world
  - Generating more graphics via the AI. Generating the graphics quickly