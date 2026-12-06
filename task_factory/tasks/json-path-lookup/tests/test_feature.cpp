#include <json/value_path.h>
#include <cassert>
int main(){Json::Value root(Json::objectValue);root["account"]["profile"]["name"]="Ada";const Json::Value* p=Json::findByPath(root,"account.profile.name");assert(p&&p->asString()=="Ada");assert(Json::findByPath(root,"")==&root);assert(!Json::findByPath(root,"account..name"));assert(!Json::findByPath(root,"account.missing"));return 0;}
