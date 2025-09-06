def konversi_suhu(nilai, dari, ke):
    dari = dari.lower()
    ke = ke.lower()

    if dari not in ["c", "f", "k"] or ke not in ["c", "f", "k"]:
        return "Error: Satuan harus C, F, atau K."

    if dari == "k" and nilai < 0:
        return "Error: Nilai Kelvin tidak boleh negatif."

    if dari == ke:
        return f"{nilai}°{dari.upper()} = {nilai}°{ke.upper()}"

    if dari == "c":
        c = nilai
    elif dari == "f":
        c = (nilai - 32) * 5/9
    elif dari == "k":
        c = nilai - 273.15

    if ke == "c":
        hasil = c
    elif ke == "f":
        hasil = (c * 9/5) + 32
    elif ke == "k":
        hasil = c + 273.15

    if ke == "k" and hasil < 0:
        return "Error: Hasil konversi Kelvin tidak boleh negatif."

    return f"{nilai}°{dari.upper()} = {hasil:.1f}°{ke.upper()}"
