from typing import Any


def get_today_exceptions() -> dict[str, Any]:
    """
    模拟查询今日异常。
    后续可以替换成真实后端接口：
    GET /api/dashboard/alarm-list
    """
    return {
        "date": "2026-05-15",
        "total": 4,
        "exceptions": [
            {
                "device_id": "SL-001",
                "device_name": "观山湖区-路灯001",
                "type": "设备离线",
                "level": "二级",
                "area": "观山湖区",
                "road": "金阳北路",
                "status": "未处理",
                "time": "09:12",
            },
            {
                "device_id": "SL-018",
                "device_name": "南明区-路灯018",
                "type": "通信异常",
                "level": "三级",
                "area": "南明区",
                "road": "花果园大街",
                "status": "处理中",
                "time": "10:35",
            },
            {
                "device_id": "SL-036",
                "device_name": "云岩区-路灯036",
                "type": "能耗异常",
                "level": "三级",
                "area": "云岩区",
                "road": "中华北路",
                "status": "未处理",
                "time": "13:20",
            },
            {
                "device_id": "SL-052",
                "device_name": "白云区-路灯052",
                "type": "灯具故障",
                "level": "二级",
                "area": "白云区",
                "road": "云环路",
                "status": "未处理",
                "time": "15:48",
            },
        ],
    }


def get_device_status(device_id: str) -> dict[str, Any]:
    """
    模拟查询单台设备状态。
    后续可以替换成真实后端接口：
    GET /api/device/{id}/detail
    """
    mock_devices = {
        "SL-001": {
            "device_id": "SL-001",
            "device_name": "观山湖区-路灯001",
            "status": "离线",
            "area": "观山湖区",
            "road": "金阳北路",
            "voltage": 0,
            "current": 0,
            "power": 0,
            "last_report_time": "2026-05-15 08:52:10",
            "suggestion": "优先检查供电状态、通信模块、SIM 卡和最近上报日志。",
        },
        "SL-018": {
            "device_id": "SL-018",
            "device_name": "南明区-路灯018",
            "status": "通信异常",
            "area": "南明区",
            "road": "花果园大街",
            "voltage": 220,
            "current": 0.8,
            "power": 176,
            "last_report_time": "2026-05-15 10:32:41",
            "suggestion": "建议检查网关状态、网络信号和通信模块。",
        },
        "SL-036": {
            "device_id": "SL-036",
            "device_name": "云岩区-路灯036",
            "status": "能耗异常",
            "area": "云岩区",
            "road": "中华北路",
            "voltage": 220,
            "current": 2.1,
            "power": 462,
            "last_report_time": "2026-05-15 13:18:22",
            "suggestion": "建议检查是否异常常亮、调光策略是否失效、功率是否持续偏高。",
        },
    }

    return mock_devices.get(
        device_id,
        {
            "device_id": device_id,
            "status": "未找到",
            "message": "当前 mock 数据中没有该设备。",
        },
    )


def get_alarm_summary() -> dict[str, Any]:
    """
    模拟查询今日告警汇总。
    后续可以替换成真实后端接口：
    GET /api/dashboard/summary
    GET /api/dashboard/alarm-list
    """
    return {
        "date": "2026-05-15",
        "total_alarm_count": 12,
        "unhandled_count": 7,
        "processing_count": 3,
        "closed_count": 2,
        "level_summary": {
            "一级": 1,
            "二级": 4,
            "三级": 6,
            "提示": 1,
        },
        "type_summary": {
            "设备离线": 3,
            "通信异常": 4,
            "能耗异常": 2,
            "灯具故障": 2,
            "电压异常": 1,
        },
        "suggestion": "建议优先处理一级和二级告警，重点关注设备离线、通信异常和主干道照明故障。",
    }