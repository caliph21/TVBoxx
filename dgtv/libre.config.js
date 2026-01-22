// API站点配置
const API_SITES = {
    feifanxianlu1: {
        api: 'http://ffzy1.tv/api.php/provide/vod',
        name: '🔅非凡线路1ᴴ',
        adult: false
    },
    feifanziyuan: {
        api: 'http://ffzy5.tv/api.php/provide/vod',
        name: '🔅非凡资源ᴴ',
        adult: false
    },
    feisuziyuan: {
        api: 'http://fszy1.com/api.php/provide/vod',
        name: '🔅飞速资源ᴴ',
        adult: false
    },
    dianyingtiantangziyuan: {
        api: 'http://caiji.dyttzyapi.com/api.php/provide/vod',
        name: '🔅电影天堂资源ᴴ',
        adult: false
    },
    zuidaziyuanwang: {
        api: 'https://api.zuidapi.com/api.php/provide/vod',
        name: '🔅最大资源网ᴴ',
        adult: false
    },
    TVkuyingshi: {
        api: 'https://www.tvkuys.xyz/api.php/app',
        name: '🔅TV酷影视ᴴ',
        adult: false
    },
    piaolingyingyuan: {
        api: 'https://p2100.net/api.php/provide/vod',
        name: '🔅飘零影院ᴴ',
        adult: false
    },
    360ziyuanwang: {
        api: 'https://360zy.com/api.php/provide/vod',
        name: '🔅360资源网ᴴ',
        adult: false
    },
    kuaicheziyuanwang: {
        api: 'https://caiji.kczyapi.com/api.php/provide/vod',
        name: '🔅快车资源网ᴴ',
        adult: false
    },
    wujinziyuanwang: {
        api: 'https://api.wujinapi.me/api.php/provide/vod',
        name: '🔅无尽资源网ᴴ',
        adult: false
    },
    77hanju: {
        api: 'https://www.77hanju.com/api.php/provide/vod',
        name: '🔅77韩剧ᴴ',
        adult: false
    },
    Ukuziyuan88: {
        api: 'https://api.ukuapi88.com/api.php/provide/vod',
        name: '🔅U酷资源88ᴴ',
        adult: false
    },
    wangwangduanju: {
        api: 'https://wwzy.tv/api.php/provide/vod',
        name: '🔅汪汪短剧ᴴ',
        adult: false
    },
    jinyingdianbo: {
        api: 'https://jinyingzy.com/api.php/provide/vod',
        name: '🔅金鹰点播ᴴ',
        adult: false
    },
    yunjieziyuanwang: {
        api: 'https://m3u8.apiyhzy.com/api.php/provide/vod',
        name: '🔅云解资源网ᴴ',
        adult: false
    },
    okziyuan: {
        api: 'https://api.okzy.org/api.php/provide/vod',
        name: '🔅ok资源ᴴ',
        adult: false
    },
    haohuaziyuanwang: {
        api: 'https://hhzyapi.com/api.php/provide/vod',
        name: '🔅豪华资源网ᴴ',
        adult: false
    },
    hongniuziyuan: {
        api: 'https://www.hongniuzy2.com/api.php/provide/vod',
        name: '🔅红牛资源ᴴ',
        adult: false
    },
    maotaiziyuan: {
        api: 'https://caiji.maotaizy.cc/api.php/provide/vod',
        name: '🔅茅台资源ᴴ',
        adult: false
    },
    sier: {
        api: 'https://42.la/api.php/provide/vod',
        name: '🔅四二ᴴ',
        adult: false
    },
    didiziyuan: {
        api: 'https://api.ddapi.cc/api.php/provide/vod',
        name: '🔅滴滴资源ᴴ',
        adult: false
    },
    doubanziyuan: {
        api: 'https://dbzy.tv/api.php/provide/vod',
        name: '🔅豆瓣资源ᴴ',
        adult: false
    },
    suboziyuanwang: {
        api: 'https://subocaiji.com/api.php/provide/vod',
        name: '🔅速播资源网ᴴ',
        adult: false
    },
    jinyingziyuanwang: {
        api: 'https://jyzyapi.com/provide/vodsea',
        name: '🔅金鹰资源网ᴴ',
        adult: false
    },
    wujinCC: {
        api: 'https://api.wujinapi.cc/api.php/provide/vod',
        name: '🔅无尽CCᴴ',
        adult: false
    },
    jisuziyuanwang: {
        api: 'https://jszyapi.com/api.php/provide/vod',
        name: '🔅极速资源网ᴴ',
        adult: false
    },
    modoudongman: {
        api: 'https://caiji.moduapi.cc/api.php/provide/vod',
        name: '🔅魔都动漫ᴴ',
        adult: false
    },
    KKziyuan: {
        api: 'https://kkzy.me/api.php/provide/vod',
        name: '🔅KK资源ᴴ',
        adult: false
    },
    wangwangAPI: {
        api: 'https://api.wwzy.tv/api.php/provide/vod',
        name: '🔅旺旺APIᴴ',
        adult: false
    },
    hongniuziyuanwang: {
        api: 'https://www.hongniuzy3.com/api.php/provide/vod',
        name: '🔅红牛资源网ᴴ',
        adult: false
    },
    wujinziyuan: {
        api: 'https://api.wujinapi.com/api.php/provide/vod',
        name: '🔅无尽资源ᴴ',
        adult: false
    },
    CKziyuan: {
        api: 'http://www.feifei67.com/api.php/provide/vod',
        name: '🔅CK资源ᴴ',
        adult: false
    },
    xinlangziyuanwang: {
        api: 'https://api.xinlangapi.com/xinlangapi.php/provide/vod',
        name: '🔅新浪资源网ᴴ',
        adult: false
    },
    huyaziyuanwang: {
        api: 'https://www.huyaapi.com/api.php/provide/vod',
        name: '🔅虎牙资源网ᴴ',
        adult: false
    },
    zuidadianbo: {
        api: 'http://zuidazy.me/api.php/provide/vod',
        name: '🔅最大点播ᴴ',
        adult: false
    },
    yinghuaziyuan: {
        api: 'https://yhzy.cc/api.php/provide/vod',
        name: '🔅樱花资源ᴴ',
        adult: false
    },
    ruyiziyuan: {
        api: 'https://cj.rycjapi.com/api.php/provide/vod',
        name: '🔅如意资源ᴴ',
        adult: false
    },
    modouziyuan: {
        api: 'https://www.mdzyapi.com/api.php/provide/vod',
        name: '🔅魔都资源ᴴ',
        adult: false
    },
    bubugaoziyuan: {
        api: 'https://api.yparse.com/api/json',
        name: '🔅步步高资源ᴴ',
        adult: false
    },
    niuniuziyuan: {
        api: 'https://api.niuniuzy.me/api.php/provide/vod/from/nnm3u8',
        name: '🔅牛牛资源ᴴ',
        adult: false
    },
    hongniu: {
        api: 'https://hongniuzy2.com/api.php/provide/vod',
        name: '🔅红牛ᴴ',
        adult: false
    },
    wujinNET: {
        api: 'https://api.wujinapi.net/api.php/provide/vod',
        name: '🔅无尽NETᴴ',
        adult: false
    },
    suoniziyuanwang: {
        api: 'https://suoniapi.com/api.php/provide/vod/from/snm3u8',
        name: '🔅索尼资源网ᴴ',
        adult: false
    },
    Ukuziyuanwang: {
        api: 'https://api.ukuapi.com/api.php/provide/vod',
        name: '🔅U酷资源网ᴴ',
        adult: false
    },
    liangziziyuanwang: {
        api: 'https://cj.lziapi.com/api.php/provide/vod',
        name: '🔅量子资源网ᴴ',
        adult: false
    },
    lajiao: {
        api: 'http://api.11bat.com/api.php/provide/vod',
        name: '🔞辣椒ᝰ',
        adult: true
    },
    fanhao: {
        api: 'http://fhapi9.com/api.php/provide/vod',
        name: '🔞番号ᝰ',
        adult: true
    },
    xianroubao: {
        api: 'https://www.xrbsp.com/api/xml.php',
        name: '🔞鲜肉包ᝰ',
        adult: true
    },
    78lebo: {
        api: 'https://lbapi9.com/api.php/provide/vod',
        name: '🔞78乐播ᝰ',
        adult: true
    },
    xiangnaier: {
        api: 'https://www.gdlsp.com/api/xml.php',
        name: '🔞香奶儿ᝰ',
        adult: true
    },
    kaixinguo: {
        api: 'https://www.kxgav.com/api/xml.php',
        name: '🔞开心果ᝰ',
        adult: true
    },
    155ziyuan: {
        api: 'https://155api.com/api.php/provide/vod',
        name: '🔞155资源ᴾ',
        adult: true
    },
    meishaonv: {
        api: 'https://www.msnii.com/api/xml.php',
        name: '🔞美少女ᝰ',
        adult: true
    },
    fuerdai: {
        api: 'http://f2dcj6.com/sapi?ac=list',
        name: '🔞富二代ᝰ',
        adult: true
    },
    pingguoxiang: {
        api: 'https://www.pgxdy.com/api/xml.php',
        name: '🔞苹果香ᝰ',
        adult: true
    },
    dadi: {
        api: 'https://dadiapi.com/api.php',
        name: '🔞大地ᝰ',
        adult: true
    },
    lebo: {
        api: 'http://lbapiby.com/api.php/provide/vod',
        name: '🔞樂播ᝰ',
        adult: true
    }
    //ARCHIVE https://telegra.ph/APIs-08-12
};