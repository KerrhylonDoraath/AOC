#include <iostream>
#include <stdio.h>
#include <stdlib.h>


auto translateAddress(int mAddr)
{
	int retOne = mAddr / 8;
	int retMod = 0x01 << (mAddr % 8);
	return retOne, retMod;
}

void main()
{
	FILE* mFile;
	fopen_s(&mFile, "aoc9.txt", "r");
	if (mFile == NULL)
	{
		printf("Could not open file.");
		return;
	}
	int entries[600][2] = { {0, 0} };
	int workingInt = 0;
	char mBuff[50] = { 0 };
	std::cout << mBuff << std::endl;
	fgets(mBuff, 49, mFile);
	int entriesIndex = 0;
	while (mBuff[0] != 0x0)
	{
		for (int i = 0; i < 50; i++)
		{
			if (mBuff[i] == 0x2C)
			{
				entries[entriesIndex][0] = workingInt;
				workingInt = 0;
			}
			if (mBuff[i] == 0x0A || mBuff[i] == 0x0)
			{
				entries[entriesIndex][1] = workingInt;
				workingInt = 0;
				break;
			}
			workingInt *= 10;
			if (mBuff[i] >= 0x30 && mBuff[i] <= 0x39)
			{
				workingInt = (workingInt + (mBuff[i] - 0x30));
			}
		}
		for (int j = 0; j < 50; j++)
		{
			mBuff[j] = 0;
		}
		fgets(mBuff, 49, mFile);
		entriesIndex += 1;
	}

	char** mData = new char* [12500];
	for (int i = 0; i < 12500; i++)
	{
		mData[i] = new char[12500];
		for (int j = 0; j < 12500; j++)
		{
			mData[i][j] = 0;
		}
	}
	for (int i = 0; i < entriesIndex; i++)
	{
		int mAddress, mMask = translateAddress(entriesIndex[
		mData[entries[i][1]][entries[i][0]] | mMask;
	}

	for (int i = 0; i < 12500; i++)
	{
		delete[] mData[i];
	}
	delete[] mData;
	return;
}