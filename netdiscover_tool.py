#!/usr/bin/env python3
"""
Netdiscover Terminal Tool
A simple Python application to make netdiscover usage easier.
"""

import subprocess
import sys
import re
import ipaddress

def validate_ip_range(ip_input):
    """
    Validate IP address or IP range format
    Supports formats like: 192.168.1.0/24, 10.0.0.1, 172.16.0.0/16
    """
    try:
        # Check if it's a network (with CIDR notation)
        if '/' in ip_input:
            ipaddress.ip_network(ip_input, strict=False)
            return True
        else:
            # Check if it's a single IP address
            ipaddress.ip_address(ip_input)
            # If single IP, add /24 as default subnet
            return ip_input + '/24'
    except ValueError:
        return False

def run_netdiscover(ip_range):
    """
    Execute netdiscover command with sudo
    """
    try:
        print(f"\n🔍 Netdiscover ishga tushirilmoqda: {ip_range}")
        print("=" * 50)
        
        # Build the command
        cmd = ['sudo', 'netdiscover', '-r', ip_range]
        
        # Execute the command
        result = subprocess.run(cmd, capture_output=False, text=True)
        
        if result.returncode == 0:
            print("\n✅ Netdiscover muvaffaqiyatli yakunlandi")
        else:
            print(f"\n❌ Xatolik yuz berdi. Return code: {result.returncode}")
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Jarayon foydalanuvchi tomonidan to'xtatildi")
    except FileNotFoundError:
        print("\n❌ Xatolik: 'netdiscover' topilmadi. Iltimos, netdiscover o'rnatilganligini tekshiring.")
        print("Ubuntu/Debian: sudo apt-get install netdiscover")
        print("CentOS/RHEL: sudo yum install netdiscover")
    except Exception as e:
        print(f"\n❌ Kutilmagan xatolik: {e}")

def main():
    """
    Main function - terminal interface
    """
    print("=" * 60)
    print("🌐 NETDISCOVER TERMINAL TOOL")
    print("=" * 60)
    print("Bu dastur netdiscover ishlatishni osonlashtiradi")
    print("Masalan: 192.168.1.0/24, 10.0.0.0/16, 172.16.1.1")
    print("-" * 60)
    
    while True:
        try:
            # Get IP address input from user
            ip_input = input("\n📍 IP manzil yoki tarmoq kiriting (chiqish uchun 'q'): ").strip()
            
            # Check for quit command
            if ip_input.lower() in ['q', 'quit', 'exit', 'chiqish']:
                print("\n👋 Dastur yakunlandi!")
                break
            
            # Validate input
            if not ip_input:
                print("❌ IP manzil kiritilmadi!")
                continue
            
            # Validate IP format
            validated_ip = validate_ip_range(ip_input)
            if validated_ip is False:
                print("❌ Noto'g'ri IP format! Masalan: 192.168.1.0/24")
                continue
            
            # If single IP was entered, use the /24 default
            if validated_ip != True:
                ip_input = validated_ip
                print(f"ℹ️  Avtomatik /24 qo'shildi: {ip_input}")
            
            # Confirm before running
            confirm = input(f"\n❓ '{ip_input}' uchun netdiscover ishga tushirilsinmi? (y/n): ").strip().lower()
            
            if confirm in ['y', 'yes', 'ha', 'h']:
                run_netdiscover(ip_input)
            else:
                print("⏭️  Bekor qilindi")
                
        except KeyboardInterrupt:
            print("\n\n👋 Dastur yakunlandi!")
            break
        except Exception as e:
            print(f"\n❌ Xatolik: {e}")

if __name__ == "__main__":
    main()
