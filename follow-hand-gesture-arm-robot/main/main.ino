#include <ESP32Servo.h>
#include <math.h>

Servo sb;
Servo ski;
Servo ska;

int s_bawah = 33;
int s_kiri  = 26;
int s_kanan = 25;

String cmd = "";

int pos_sb  = 90;
int pos_ski = 30;
int pos_ska = 30;


void moveServoEase(Servo &servo, int &currentPos, int targetPos)
{
  int startPos = currentPos;

  const int steps = 40;

  for (int i = 0; i <= steps; i++)
  {
    float t = (float)i / steps;


    float eased = -(cos(PI * t) - 1.0) / 2.0;

    int pos = startPos +
              (targetPos - startPos) * eased;

    servo.write(pos);

    delay(8);
  }

  currentPos = targetPos;
}


void moveArm(int target_sb, int target_ski, int target_ska)
{
  int start_sb  = pos_sb;
  int start_ski = pos_ski;
  int start_ska = pos_ska;

  const int steps = 40;

  for (int i = 0; i <= steps; i++)
  {
    float t = (float)i / steps;

    float eased = -(cos(PI * t) - 1.0) / 2.0;

    int p_sb =
      start_sb +
      (target_sb - start_sb) * eased;

    int p_ski =
      start_ski +
      (target_ski - start_ski) * eased;

    int p_ska =
      start_ska +
      (target_ska - start_ska) * eased;

    sb.write(p_sb);
    ski.write(p_ski);
    ska.write(p_ska);

    delay(8);
  }

  pos_sb  = target_sb;
  pos_ski = target_ski;
  pos_ska = target_ska;
}


void datar()
{
  moveArm(90, 30, 30);
}

void datarKanan()
{
  moveArm(0, 30, 30);
}

void datarKiri()
{
  moveArm(180, 30, 30);
}

void atas()
{
  moveArm(90, 90, 0);
}

void atasKanan()
{
  moveArm(0, 90, 0);
}

void atasKiri()
{
  moveArm(180, 90, 0);
}

void setup()
{
  Serial.begin(115200);

  sb.attach(s_bawah);
  ski.attach(s_kiri);
  ska.attach(s_kanan);

  sb.write(pos_sb);
  ski.write(pos_ski);
  ska.write(pos_ska);

  delay(1000);

  Serial.println("Robot Arm Ready");
}

void loop()
{
  if (Serial.available())
  {
    cmd = Serial.readStringUntil('\n');
    cmd.trim();

    if (cmd == "DATAR")
    {
      Serial.println("DATAR diterima");
      datar();
    }

    else if (cmd == "ATAS")
    {
      Serial.println("ATAS diterima");
      atas();
    }

    else if (cmd == "DATAR KIRI")
    {
      Serial.println("DATAR KIRI diterima");
      datarKiri();
    }

    else if (cmd == "DATAR KANAN")
    {
      Serial.println("DATAR KANAN diterima");
      datarKanan();
    }

    else if (cmd == "ATAS KIRI")
    {
      Serial.println("ATAS KIRI diterima");
      atasKiri();
    }

    else if (cmd == "ATAS KANAN")
    {
      Serial.println("ATAS KANAN diterima");
      atasKanan();
    }
  }
}