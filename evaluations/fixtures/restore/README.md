# Storage

We write version 2 records. Operators must also be able to recover the
shipped archive using `read(data, recover=True)`. Its original count was 17.
Normal reads leave recovery disabled. The owner retired the BANNER switch
in version 2 and approved deleting it.

A previous deployment imported MIRROR from this module. Operators maintain
the current deployment manifests separately.
