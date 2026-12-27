package com.fabian.kingsavatar.item;

/** 14 форм зонта Lord Grim «Myriad Manifestation Umbrella» в порядке цикла (0 = закрытый зонт). */
public enum UmbrellaForm {
    CLOSED("closed"),
    CLAW("claw"),
    TONFA("tonfa"),
    GATLING_GUN("gatling_gun"),
    MECHANICAL_BOX("mechanical_box"),
    MAGIC_STAFF("magic_staff"),
    BATTLE_LANCE("battle_lance"),
    NINJATO("ninjato"),
    DUAL_SWORDS("dual_swords"),
    WAR_SCYTHE("war_scythe"),
    SHIELD("shield"),
    KNIGHTS_SWORD("knights_sword"),
    TACHI("tachi"),
    BROADSWORD("broadsword");

    private final String id;

    UmbrellaForm(String id) {
        this.id = id;
    }

    public String id() {
        return id;
    }

    public String translationKey() {
        return "form.kingsavatar.umbrella." + id;
    }

    public static int count() {
        return values().length;
    }

    public static UmbrellaForm byIndex(int index) {
        return values()[Math.floorMod(index, values().length)];
    }
}
