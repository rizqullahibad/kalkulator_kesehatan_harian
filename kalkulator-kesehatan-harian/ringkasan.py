"""Pembuatan ringkasan konsumsi harian."""

def ringkasan_harian(daftar_makanan, kebutuhan_kalori=None,
                     kebutuhan_air=None, air_diminum=0):
    total_kalori = round(
        sum(item.get("total_kalori", 0) for item in daftar_makanan), 2
    )

    if kebutuhan_kalori is not None:
        selisih_kalori = round(kebutuhan_kalori - total_kalori, 2)
        if selisih_kalori > 0:
            status_kalori = "Asupan tercatat masih di bawah estimasi kebutuhan"
        elif selisih_kalori < 0:
            status_kalori = "Asupan tercatat melebihi estimasi kebutuhan"
        else:
            status_kalori = "Asupan tercatat sama dengan estimasi kebutuhan"
    else:
        selisih_kalori = None
        status_kalori = "Estimasi kebutuhan kalori tidak tersedia"

    if kebutuhan_air is not None:
        sisa_air = max(round(kebutuhan_air - air_diminum, 2), 0)
        persentase_air = round((air_diminum / kebutuhan_air) * 100, 1) if kebutuhan_air else 0
    else:
        sisa_air = None
        persentase_air = None

    return {
        "total_kalori": total_kalori,
        "kebutuhan_kalori": kebutuhan_kalori,
        "selisih_kalori": selisih_kalori,
        "status_kalori": status_kalori,
        "air_diminum": round(air_diminum, 2),
        "kebutuhan_air": kebutuhan_air,
        "sisa_air_estimasi": sisa_air,
        "persentase_air": persentase_air,
    }
