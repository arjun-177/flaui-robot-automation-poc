import keyboard
import subprocess
import os
import glob
import time
import psutil

def check_protractor_running():
    for process in psutil.process_iter(['pid', 'name']):
        try:
            if 'protractor' in process.info['name'].lower():
                print("✅ Protractor detected running!")
                return True
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    print("❌ Protractor application not detected!")
    return False


def run_robot_automation():
    
    # Check if Protractor process is running
    if not check_protractor_running():
        print("💡 Please open Protractor first, then press SPACE again.")
        return
    
    
    print("✅ All checks passed! Starting extraction...")
    
    # Run robot automation
    result = subprocess.run([
        'robot',
        '--outputdir', 'src/results',
        '--log', 'NONE',
        '--report', 'NONE', 
        '--output', 'NONE',
        'src/extract_customer.robot'
    ])
    
    time.sleep(2)
    
    # delete ALL unwanted files
    try:
        for file in glob.glob('src/results/test_*.png'):
            os.remove(file)
        for file in glob.glob('src/results/*.robot'):
            os.remove(file)
        print("🧹 Cleaned up all debug files - only JSON remains!")
    except Exception as e:
        print(f"Cleanup note: {e}")
        
    if result.returncode == 0:
        print("✅ Automation completed successfully!")
        
        # Show result
        try:
            with open('src/results/customer_data.json', 'r', encoding='utf-8') as f:
                import json
                data = json.load(f)
                print(f"📋 Extracted {len(data)} customer fields!")
        except:
            print("📋 Extraction completed!")
    else:
        print("❌ Automation failed. Please check Protractor and try again.")

print("Press SPACE to extract customer data...")
keyboard.on_press_key('space', lambda _: run_robot_automation())
keyboard.wait()
