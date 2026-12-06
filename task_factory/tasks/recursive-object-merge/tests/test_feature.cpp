#include <json/value_merge.h>
#include <cassert>
int main(){Json::Value a(Json::objectValue),b(Json::objectValue);a["user"]["name"]="Ada";a["count"]=1;b["user"]["role"]="admin";b["count"]=2;Json::mergeObjects(a,b);assert(a["user"]["name"].asString()=="Ada"&&a["user"]["role"].asString()=="admin");assert(a["count"].asInt()==2);Json::mergeObjects(a,b,false);assert(a["count"].asInt()==2);return 0;}
