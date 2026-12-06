#include <json/value_diff.h>
#include <cassert>
int main(){Json::Value a(Json::objectValue),b(Json::objectValue);a["keep"]=1;a["change"]="old";a["remove"]=true;a["nested"]["x"]=1;b["keep"]=1;b["change"]="new";b["add"]=9;b["nested"]["x"]=2;Json::Value d=Json::diffObjects(a,b);assert(d["added"]["add"].asInt()==9);assert(d["removed"]["remove"].asBool());assert(d["changed"]["change"].asString()=="new");assert(d["changed"]["nested"]["x"].asInt()==2);assert(d["added"].size()==1&&d["removed"].size()==1&&d["changed"].size()==2);assert(a["change"].asString()=="old");return 0;}
