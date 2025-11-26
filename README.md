# LOBC - Local Broadcast Clipboard

**LOBC** is a lightweight, local network clipboard broadcasting tool designed for classrooms or small teams. Teachers/admins can share text content, and students can view and copy it in real-time without internet access.

---

## Features

* Admin panel to add, edit, or paste any content.
* Student view to read and copy content with one click.
* Fully local: runs on `localhost` and accessible on the same network.
* Clean, professional UI.
* Minimal dependencies, plug-and-play.

---

## MVP File Structure

```
LOBC/
│
├─ app.py             # Flask backend
├─ data.txt           # Stores clipboard content
├─ templates/
│   ├─ admin.html     # Admin page
│   └─ view.html      # Student page
├─ static/
│   └─ style.css      # Shared styles
```

---

## Requirements

* Python 3.x
* Flask (`pip install flask`)

---

## Usage

1. Clone/download the repository.
2. Install Flask:

   ```bash
   pip install flask
   ```
3. Start the server:

   ```bash
   python app.py
   ```
4. Access pages:

   * Admin: `http://<your_local_ip>:5000/admin`
   * Student: `http://<your_local_ip>:5000/view`

> Note: Replace `<your_local_ip>` with the IP of the machine running the server on your local network.

5. Admin adds content → Students refresh/copy content.

---

## Screenshots

**Admin Page**

* Text area to paste content
* Save button to broadcast

**Student Page**

* Read-only text area
* Copy button for easy access

---

## License

MIT License – free to use, modify, and distribute within local networks.

---

## Future Enhancements

* Auto-refresh student view for real-time updates.
* User authentication for multiple admins.
* Rich text formatting support.
