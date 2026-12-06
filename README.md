# Lumiqor: Flask app

A small Flask app that serves the Lumiqor website.

```
lumiqor-flask/
├── app.py              Flask app (routes: / and /health)
├── requirements.txt    Flask + gunicorn
├── startup.txt         Startup command for Azure
├── templates/
│   └── index.html      The website
└── static/
    ├── img/            Product images
    └── brand/          Lumiqor logo files and site icons
```

## 1. Run it on your computer

You need Python 3.10 or newer.

```bash
cd lumiqor-flask
python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## 2. Deploy to Azure App Service

### Option A: Azure CLI (quickest)

1. Install the Azure CLI: https://learn.microsoft.com/cli/azure/install-azure-cli
2. Sign in:
   ```bash
   az login
   ```
3. From inside the `lumiqor-flask` folder, create and deploy the app in one step.
   The app name must be unique across Azure, so add something of your own to it:
   ```bash
   az webapp up --name lumiqor-<yourname> --runtime "PYTHON:3.12" --sku F1 --location centralindia
   ```
   `F1` is the free tier. If your subscription has no free quota left, use `B1`.
4. Set the startup command:
   ```bash
   az webapp config set --name lumiqor-<yourname> --resource-group <resource-group-shown-by-the-last-command> --startup-file "gunicorn --bind=0.0.0.0 --timeout 600 app:app"
   ```
5. Open `https://lumiqor-<yourname>.azurewebsites.net`.

To redeploy after a change, run the same `az webapp up` command again.

### Option B: Azure Portal and a zip upload

1. In the Azure Portal, choose **Create a resource > Web App**.
   - Publish: **Code**
   - Runtime stack: **Python 3.12**
   - Operating system: **Linux**
   - Pricing plan: **Free F1** (or Basic B1)
2. When the app is created, open it and go to **Settings > Environment variables**.
   Add `SCM_DO_BUILD_DURING_DEPLOYMENT` with the value `true`, then save.
   This makes Azure install the packages in `requirements.txt`.
3. Go to **Settings > Configuration > General settings** and set the
   **Startup Command** to:
   ```
   gunicorn --bind=0.0.0.0 --timeout 600 app:app
   ```
   Save.
4. Zip the **contents** of this folder, so `app.py` is at the top of the zip and not inside a subfolder.
5. Upload the zip with the Azure CLI:
   ```bash
   az webapp deploy --name <your-app-name> --resource-group <your-resource-group> --src-path app.zip --type zip
   ```
   Or open `https://<your-app-name>.scm.azurewebsites.net/ZipDeployUI` and drag the zip onto the page.
6. Open `https://<your-app-name>.azurewebsites.net`.

### If the page doesn't load

- Visit `/health` on your site. If it shows `{"status": "ok"}`, Flask is running.
- In the Portal, open **Monitoring > Log stream** to see startup errors.
- "Application Error" right after deploy usually means the startup command is missing or the packages weren't installed. Check steps 2 and 3.
- The first request on the free tier can take 20–30 seconds while the app wakes up.
