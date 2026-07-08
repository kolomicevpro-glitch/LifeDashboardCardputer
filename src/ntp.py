# NTP Time Synchronization
# Synchronize time with NTP server via WiFi

import ntptime
import time
import network

class NTPManager:
    """Manage NTP time synchronization"""
    
    NTP_SERVER = 'pool.ntp.org'
    TIMEOUT = 10000  # milliseconds
    
    def __init__(self):
        self.wlan = None
        self.last_sync = 0
        self.sync_interval = 3600  # Sync every hour
    
    def connect_wifi(self, ssid, password):
        """Connect to WiFi network"""
        try:
            self.wlan = network.WLAN(network.STA_IF)
            self.wlan.active(True)
            
            if not self.wlan.isconnected():
                print(f"🔗 Connecting to {ssid}...")
                self.wlan.connect(ssid, password)
                
                # Wait for connection
                timeout = time.ticks_ms() + self.TIMEOUT
                while not self.wlan.isconnected():
                    if time.ticks_ms() > timeout:
                        print("❌ WiFi connection timeout")
                        return False
                    time.sleep(0.1)
                
                print("✅ WiFi connected")
                return True
            else:
                print("✅ WiFi already connected")
                return True
        
        except Exception as e:
            print(f"❌ WiFi error: {e}")
            return False
    
    def disconnect_wifi(self):
        """Disconnect from WiFi"""
        try:
            if self.wlan:
                self.wlan.active(False)
                print("🔌 WiFi disconnected")
                return True
        except Exception as e:
            print(f"❌ WiFi disconnect error: {e}")
            return False
    
    def sync(self, ssid=None, password=None):
        """Synchronize time via NTP"""
        try:
            # Check if sync is needed
            current_time = time.time()
            if current_time - self.last_sync < self.sync_interval:
                print("⏱️ NTP sync not needed yet")
                return True
            
            # Connect to WiFi if credentials provided
            if ssid and password:
                if not self.connect_wifi(ssid, password):
                    return False
            
            # Sync time
            print("⏱️ Syncing time with NTP...")
            ntptime.settime()
            
            self.last_sync = current_time
            print("✅ NTP sync successful")
            return True
        
        except Exception as e:
            print(f"❌ NTP sync error: {e}")
            return False
    
    def is_connected(self):
        """Check if WiFi is connected"""
        if self.wlan:
            return self.wlan.isconnected()
        return False
    
    def get_connection_info(self):
        """Get WiFi connection info"""
        if self.wlan and self.wlan.isconnected():
            return self.wlan.ifconfig()
        return None
