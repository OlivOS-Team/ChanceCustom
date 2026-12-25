r"""
_________ ___________________ ____  __.
\_   ___ \\_   ___ \______   \    |/ _|
/    \  \//    \  \/|     ___/      <
\     \___\     \___|    |   |    |  \
 \______  /\______  /____|   |____|__ \
        \/        \/                 \/
@File      :   replyCore.py
@Author    :   lunzhiPenxil仑质
@Contact   :   lunzhipenxil@gmail.com
@License   :   AGPL
@Copyright :   (C) 2020-2026, OlivOS-Team
@Desc      :   None
"""

import OlivOS
import ChanceCustom

import re
import random

globalValDict = {}


def unity_reply(plugin_event: OlivOS.API.Event, Proc: OlivOS.pluginAPI.shallow, event_name: str):
    reply_runtime(plugin_event=plugin_event, Proc=Proc, event_name=event_name)


def getValDictUnity(valDict: dict):
    if 'funcValRawGData' in globalValDict:
        valDict['funcValRawGData'] = globalValDict['funcValRawGData'].copy()
    if 'valRawGData' in globalValDict:
        valDict['valRawGData'] = globalValDict['valRawGData'].copy()
    if 'valGData' in globalValDict:
        valDict['valGData'] = globalValDict['valGData'].copy()
    if 'innerVal' in valDict and 'bot_hash' in valDict['innerVal']:
        bot_hash = valDict['innerVal']['bot_hash']
        if 'valRawGOData' in globalValDict and bot_hash in globalValDict['valRawGOData']:
            valDict['valRawGOData'] = globalValDict['valRawGOData'][bot_hash].copy()
        if 'valGOData' in globalValDict and bot_hash in globalValDict['valGOData']:
            valDict['valGOData'] = globalValDict['valGOData'][bot_hash].copy()


def setValDictUnity(valDict: dict):
    if 'funcValRawGData' in valDict:
        globalValDict['funcValRawGData'] = valDict['funcValRawGData'].copy()
    if 'valRawGData' in valDict:
        globalValDict['valRawGData'] = valDict['valRawGData'].copy()
    if 'valGData' in valDict:
        globalValDict['valGData'] = valDict['valGData'].copy()
    if 'innerVal' in valDict and 'bot_hash' in valDict['innerVal']:
        bot_hash = valDict['innerVal']['bot_hash']
        if 'valRawGOData' not in globalValDict:
            globalValDict['valRawGOData'] = {}
        if 'valRawGOData' in valDict:
            globalValDict['valRawGOData'][bot_hash] = valDict['valRawGOData'].copy()
        if 'valGOData' not in globalValDict:
            globalValDict['valGOData'] = {}
        if 'valGOData' in valDict:
            globalValDict['valGOData'][bot_hash] = valDict['valGOData'].copy()


def getFakePluginEvent(valDict: dict, plugin_event: OlivOS.API.Event, event_name: str, message: str):
    if 'poke_private' == event_name:
        valDict['innerVal']['plugin_event'] = ChanceCustom.replyEvent.getReRxEvent_private_message(
            src=plugin_event, message=message
        )
    elif 'poke_group' == event_name:
        valDict['innerVal']['plugin_event'] = ChanceCustom.replyEvent.getReRxEvent_group_message(
            src=plugin_event, message=message
        )


def getValDict(valDict: dict, plugin_event: OlivOS.API.Event, Proc: OlivOS.pluginAPI.shallow, event_name: str):
    # 内置变量，用于内部调用
    valDict['innerVal'] = {}
    valDict['innerVal']['plugin_event'] = plugin_event
    valDict['innerVal']['Proc'] = Proc
    valDict['innerVal']['platform'] = plugin_event.platform
    valDict['innerVal']['event_name'] = event_name
    valDict['innerVal']['bot_hash'] = 'unity'
    valDict['innerVal']['chat_id'] = ''
    valDict['innerVal']['replaceReply'] = None
    if 'group_message' == event_name:
        valDict['innerVal']['bot_hash'] = plugin_event.bot_info.hash
        valDict['innerVal']['host_id'] = plugin_event.data.host_id
        valDict['innerVal']['group_id'] = plugin_event.data.group_id
        valDict['innerVal']['hag_id'] = plugin_event.data.group_id
        if plugin_event.data.host_id is not None:
            valDict['innerVal']['hag_id'] = '%s|%s' % (str(plugin_event.data.host_id), str(plugin_event.data.group_id))
        valDict['innerVal']['user_id'] = plugin_event.data.user_id
        valDict['innerVal']['chat_id'] = 'GROUP:%s' % str(valDict['innerVal']['hag_id'])
    elif 'private_message' == event_name:
        valDict['innerVal']['bot_hash'] = plugin_event.bot_info.hash
        valDict['innerVal']['user_id'] = plugin_event.data.user_id
        valDict['innerVal']['chat_id'] = 'USER:%s' % str(valDict['innerVal']['user_id'])
    elif 'poke_private' == event_name:
        valDict['innerVal']['bot_hash'] = plugin_event.bot_info.hash
        valDict['innerVal']['user_id'] = str(plugin_event.data.user_id)
        valDict['innerVal']['event_name'] = 'private_message'
        valDict['innerVal']['chat_id'] = 'USER:%s' % str(valDict['innerVal']['user_id'])
    elif 'poke_group' == event_name:
        valDict['innerVal']['bot_hash'] = plugin_event.bot_info.hash
        valDict['innerVal']['user_id'] = str(plugin_event.data.user_id)
        valDict['innerVal']['event_name'] = 'group_message'
        valDict['innerVal']['host_id'] = None
        valDict['innerVal']['group_id'] = plugin_event.data.group_id
        valDict['innerVal']['hag_id'] = plugin_event.data.group_id
        valDict['innerVal']['chat_id'] = 'GROUP:%s' % str(valDict['innerVal']['hag_id'])
    elif 'init' == event_name:
        valDict['innerVal']['user_id'] = str(88888888)
        valDict['innerVal']['event_name'] = 'group_message'
        valDict['innerVal']['host_id'] = None
        valDict['innerVal']['group_id'] = str(88888888)
        valDict['innerVal']['hag_id'] = str(88888888)
        valDict['innerVal']['chat_id'] = 'GROUP:%s' % str(valDict['innerVal']['hag_id'])

    # 预设变量，用于供外部调用
    valDict['defaultVal'] = {}
    valDict['defaultVal']['当前群号'] = ''
    valDict['defaultVal']['当前频道号'] = ''
    valDict['defaultVal']['发送者QQ'] = ''
    valDict['defaultVal']['发送者ID'] = ''
    valDict['defaultVal']['艾特'] = ''
    if event_name in ['init']:
        valDict['defaultVal']['发送者QQ'] = str(88888888)
        valDict['defaultVal']['发送者ID'] = str(88888888)
        valDict['defaultVal']['艾特'] = '[CQ:at,qq=%s]' % str(88888888)
    else:
        valDict['defaultVal']['发送者QQ'] = str(plugin_event.data.user_id)
        valDict['defaultVal']['发送者ID'] = str(plugin_event.data.user_id)
        valDict['defaultVal']['艾特'] = '[CQ:at,qq=%s]' % str(plugin_event.data.user_id)
    valDict['defaultVal']['发送者昵称'] = ''
    if event_name in ['poke_group', 'poke_private']:
        resObj = plugin_event.get_stranger_info(plugin_event.data.user_id)
        if resObj is not None and resObj['active']:
            valDict['defaultVal']['发送者昵称'] = resObj['data']['name']
    elif event_name in ['init']:
        pass
    else:
        if 'name' in plugin_event.data.sender:
            valDict['defaultVal']['发送者昵称'] = plugin_event.data.sender['name']
    valDict['defaultVal']['机器人QQ'] = str(plugin_event.bot_info.id)
    valDict['defaultVal']['机器人ID'] = str(plugin_event.bot_info.id)
    if event_name in ['group_message', 'poke_group']:
        valDict['defaultVal']['当前群号'] = plugin_event.data.group_id
    elif event_name in ['init']:
        valDict['defaultVal']['当前群号'] = str(88888888)


def reply_runtime(plugin_event: OlivOS.API.Event, Proc: OlivOS.pluginAPI.shallow, event_name: str):
    tmp_dictCustomData = ChanceCustom.load.dictCustomData
    tmp_hash_list = ['unity', plugin_event.bot_info.hash]
    tmp_message = ''
    if event_name in ['poke']:
        tmp_message = '[戳一戳]'
    elif event_name in ['init']:
        tmp_message = '[初始化]'
    else:
        tmp_message = plugin_event.data.message
    flag_matchPlace_target = 0
    valDict = {}

    flag_fetch = False
    if 'group_message' == event_name:
        flag_matchPlace_target |= 0b01
    elif 'private_message' == event_name:
        flag_matchPlace_target |= 0b10
    elif 'poke' == event_name:
        if str(plugin_event.data.target_id) == str(plugin_event.bot_info.id):
            if plugin_event.data.group_id in [-1, '-1', None]:
                flag_matchPlace_target |= 0b10
                event_name = 'poke_private'
            else:
                flag_matchPlace_target |= 0b01
                event_name = 'poke_group'
        else:
            return
    elif 'init' == event_name:
        flag_matchPlace_target |= 0b01
        flag_fetch = True

    getValDict(valDict, plugin_event, Proc, event_name)
    getFakePluginEvent(valDict, plugin_event, event_name, tmp_message)

    getValDictUnity(valDict)

    if not ChanceCustom.replyContent.contextRegTryHit(
        message=tmp_message, event_name=event_name, valDict=valDict, bot_hash=plugin_event.bot_info.hash
    ):
        return

    # 戳一戳不消耗等待中的输入流；规则范围和 Markdown 则按实际群聊或私聊处理。
    if event_name in ('poke_group', 'poke_private'):
        event_name = valDict['innerVal']['event_name']

    bot_hash_last = None
    for tmp_hash_list_this in tmp_hash_list:
        bot_hash_last = tmp_hash_list_this
        valDict['innerVal']['bot_hash'] = tmp_hash_list_this
        valDict['innerVal']['bot_hash_self'] = plugin_event.bot_info.hash
        # 应用重定向逻辑（对于非unity的hash，仅在OlivaDiceCore可用时）
        if tmp_hash_list_this != 'unity' and 'OlivaDiceCore' in ChanceCustom.load.listPlugin:
            try:
                import OlivaDiceCore

                redirected_hash = OlivaDiceCore.userConfig.getRedirectedBotHash(tmp_hash_list_this)
            except Exception:
                redirected_hash = tmp_hash_list_this
        else:
            redirected_hash = tmp_hash_list_this

        if redirected_hash in tmp_dictCustomData['data']:
            tmp_dictCustomData_this = tmp_dictCustomData['data'][redirected_hash]
            it_list_tmp_dictCustomData = ChanceCustom.load.getCustomDataSortKeyList(
                data=tmp_dictCustomData_this, reverse=False
            )
            for key_this in it_list_tmp_dictCustomData:
                flag_matchPlace = int(tmp_dictCustomData_this[key_this]['matchPlace'])

                get_division = False

                if (
                    not tmp_dictCustomData_this[key_this].get('division')
                    or str(tmp_dictCustomData_this[key_this]['division']) == '0'
                    or str(tmp_dictCustomData_this[key_this]['division']) == '1'
                ):
                    get_division = True
                elif 'group_message' == event_name and str(plugin_event.data.group_id) in str(
                    tmp_dictCustomData_this[key_this]['division']
                ).split('*'):
                    get_division = True
                elif (
                    'private_message' == event_name
                    and str(plugin_event.data.user_id) in str(tmp_dictCustomData_this[key_this]['division']).split('*')
                    and flag_matchPlace & 0b10 != 0
                ):
                    get_division = True

                if (flag_matchPlace_target & flag_matchPlace) != 0 and get_division:
                    if flag_fetch:
                        res_re = None
                        if tmp_message == '[初始化]':
                            res_re = re.match(r'^\[初始化.*\]$', key_this)
                        if res_re is not None:
                            _reply_pages(plugin_event, tmp_dictCustomData_this[key_this]['value'], valDict, event_name)
                            continue
                    elif 'full' == tmp_dictCustomData_this[key_this]['matchType']:
                        if tmp_message == tmp_dictCustomData_this[key_this]['key']:
                            if ChanceCustom.replyFilter.preFilter(
                                replyKey=tmp_dictCustomData_this[key_this]['key'],
                                replyValue=tmp_dictCustomData_this[key_this]['value'],
                                valDict=valDict,
                            ):
                                _reply_pages(
                                    plugin_event, tmp_dictCustomData_this[key_this]['value'], valDict, event_name
                                )
                            break
                    elif 'contain' == tmp_dictCustomData_this[key_this]['matchType']:
                        if (
                            tmp_dictCustomData_this[key_this]['key'] != ''
                            and tmp_dictCustomData_this[key_this]['key'] in tmp_message
                        ):
                            res_re_list = tmp_message.split(tmp_dictCustomData_this[key_this]['key'])
                            count = 1
                            for res_re_list_this in res_re_list:
                                key = '内容%s' % str(count)
                                value = ''
                                if type(res_re_list_this) is str:
                                    value = res_re_list_this
                                elif res_re_list_this is not None:
                                    value = ''
                                valDict[key] = codeEscape(value)
                                count += 1
                            if ChanceCustom.replyFilter.preFilter(
                                replyKey=tmp_dictCustomData_this[key_this]['key'],
                                replyValue=tmp_dictCustomData_this[key_this]['value'],
                                valDict=valDict,
                            ):
                                _reply_pages(
                                    plugin_event, tmp_dictCustomData_this[key_this]['value'], valDict, event_name
                                )
                            break
                    elif 'perfix' == tmp_dictCustomData_this[key_this]['matchType']:
                        if tmp_message.startswith(tmp_dictCustomData_this[key_this]['key']):
                            valDict['内容1'] = codeEscape(tmp_message[len(tmp_dictCustomData_this[key_this]['key']) :])
                            if ChanceCustom.replyFilter.preFilter(
                                replyKey=tmp_dictCustomData_this[key_this]['key'],
                                replyValue=tmp_dictCustomData_this[key_this]['value'],
                                valDict=valDict,
                            ):
                                _reply_pages(
                                    plugin_event, tmp_dictCustomData_this[key_this]['value'], valDict, event_name
                                )
                            break
                    elif 'reg' == tmp_dictCustomData_this[key_this]['matchType']:
                        try:
                            res_re = re.match('^%s$' % tmp_dictCustomData_this[key_this]['key'], tmp_message)
                        except (re.error, RecursionError, OverflowError) as e:
                            Proc.log(
                                1,
                                'ChanceCustom 规则[%s]的正则表达式无效，已跳过: %s'
                                % (tmp_dictCustomData_this[key_this]['key'], e)
                            )
                            continue
                        if res_re is not None:
                            res_re_list = res_re.groups()
                            count = 1
                            for res_re_list_this in res_re_list:
                                key = '内容%s' % str(count)
                                value = ''
                                if type(res_re_list_this) is str:
                                    value = res_re_list_this
                                elif res_re_list_this is not None:
                                    value = ''
                                valDict[key] = codeEscape(value)
                                count += 1
                            if ChanceCustom.replyFilter.preFilter(
                                replyKey=tmp_dictCustomData_this[key_this]['key'],
                                replyValue=tmp_dictCustomData_this[key_this]['value'],
                                valDict=valDict,
                            ):
                                _reply_pages(
                                    plugin_event, tmp_dictCustomData_this[key_this]['value'], valDict, event_name
                                )
                            break

    if bot_hash_last is not None and valDict['innerVal']['replaceReply'] is not None:
        _reply_pages(plugin_event, valDict['innerVal']['replaceReply'], valDict, event_name)

    setValDictUnity(valDict)


def codeDisEscape(data):
    res = data
    for key_this in ChanceCustom.replyReg.listRegTotalDisEscape:
        res = res.replace(key_this[0], key_this[1])
    return res


def codeEscape(data):
    res = data
    for key_this in ChanceCustom.replyReg.listRegTotalEscape:
        res = res.replace(key_this[0], key_this[1])
    return res


def _reply_pages(plugin_event, value, valDict, event_name):
    for page in random.choice(value.split('*')).split('[分页]'):
        options = {}
        message = ChanceCustom.replyReg.replyValueRegTotal(page, valDict, page_options=options)
        if not message or (options.get('markdown') and not message.strip()):
            continue
        if (options.get('markdown') and plugin_event.platform.get('sdk') == 'qqGuildv2_link'
                and plugin_event.indeAPI.hasAPI('create_markdown_message')
                and event_name in ('group_message', 'private_message')):
            data = plugin_event.data
            if 'flag_from_qq' in data.extend:
                private = event_name == 'private_message'
                if data.extend['flag_from_qq']:
                    chat_type = 'qq_private' if private else 'qq_group'
                    chat_id = data.user_id if private else data.group_id
                    msg_id = None  # QQ 群和单聊由适配器取当前事件的被动回复凭据。
                else:
                    chat_type = 'guild_private' if private else 'guild_channel'
                    chat_id = data.extend.get('host_group_id') if private else data.group_id
                    msg_id = data.extend.get('reply_msg_id')
                if chat_id:
                    plugin_event.indeAPI.create_markdown_message(
                        chat_type, chat_id, {'content': message}, msg_id=msg_id
                    )
                    continue  # 已尝试发送，不因拒收、超时或结果未知补发同一页。
        reply(plugin_event, message)


def reply(plugin_event: OlivOS.API.Event, message: str):
    plugin_event.reply(message)


def send(plugin_event: OlivOS.API.Event, send_type: str, target_id: str, message: str, host_id: 'str|None' = None):
    plugin_event.send(send_type, target_id, message, host_id=host_id)
